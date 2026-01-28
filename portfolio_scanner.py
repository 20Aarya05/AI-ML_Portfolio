#!/usr/bin/env python3
"""
AI Portfolio Scanner
Automatically scans project directories and generates portfolio data
"""

import os
import json
import re
from datetime import datetime
from pathlib import Path
import subprocess
import time
from typing import Dict, List, Any

class PortfolioScanner:
    def __init__(self, root_directory: str = ".."):
        self.root_directory = Path(root_directory).resolve()
        self.config = self.load_config()
        self.portfolio_data = {
            "projects": [],
            "stats": {},
            "last_updated": datetime.now().isoformat()
        }
        
        # Load settings from config
        self.project_types = self.config.get("project_types", {})
        self.tech_patterns = self._build_tech_patterns()
        self.category_mappings = self.config.get("category_mappings", {})

    def load_config(self) -> Dict[str, Any]:
        """Load configuration from config.json"""
        config_path = Path(__file__).parent / "config.json"
        try:
            with open(config_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print("⚠️  config.json not found, using default settings")
            return self._get_default_config()
        except json.JSONDecodeError as e:
            print(f"⚠️  Error parsing config.json: {e}")
            return self._get_default_config()

    def _get_default_config(self) -> Dict[str, Any]:
        """Get default configuration"""
        return {
            "project_types": {
                "Kaggle_Competitions": {"type": "kaggle"},
                "Personal_Projects": {"type": "personal"},
                "SheriyansAI": {"type": "learning"}
            },
            "technology_patterns": {},
            "category_mappings": {}
        }

    def _build_tech_patterns(self) -> Dict[str, List[str]]:
        """Build technology patterns from config"""
        patterns = {}
        tech_config = self.config.get("technology_patterns", {})
        
        for tech, config in tech_config.items():
            patterns[tech] = config.get("patterns", [])
        
        # Add default patterns if not in config
        default_patterns = {
            "Python": [".py", ".ipynb"],
            "Jupyter": [".ipynb"],
            "TensorFlow": ["tensorflow", "tf.", "keras"],
            "PyTorch": ["torch", "pytorch"],
            "Scikit-learn": ["sklearn", "scikit"],
            "Pandas": ["pandas", "pd."],
            "NumPy": ["numpy", "np."],
            "OpenCV": ["cv2", "opencv"],
            "Matplotlib": ["matplotlib", "plt."],
            "Seaborn": ["seaborn", "sns."],
            "XGBoost": ["xgboost", "xgb"],
            "Deep Learning": ["neural", "network", "deep", "cnn", "rnn", "ann"],
            "Machine Learning": ["classifier", "regression", "model", "ml"],
            "Computer Vision": ["image", "vision", "detection", "recognition"],
            "NLP": ["nlp", "text", "language", "bert", "transformer"],
            "Data Science": ["analysis", "visualization", "statistics"]
        }
        
        for tech, default_patterns in default_patterns.items():
            if tech not in patterns:
                patterns[tech] = default_patterns
        
        return patterns

    def scan_projects(self) -> Dict[str, Any]:
        """Main method to scan all projects and generate portfolio data"""
        print("🔍 Scanning project directories...")
        
        for item in self.root_directory.iterdir():
            if item.is_dir() and not item.name.startswith('.'):
                self._scan_directory(item)
        
        self._generate_stats()
        self._save_portfolio_data()
        
        print(f"✅ Scan complete! Found {len(self.portfolio_data['projects'])} projects")
        return self.portfolio_data

    def _scan_directory(self, directory: Path):
        """Scan a specific directory for projects"""
        project_config = self.project_types.get(directory.name, {"type": "other"})
        project_type = project_config.get("type", "other")
        
        if directory.name in ["Kaggle_Competitions", "Personal_Projects", "SheriyansAI"]:
            # Scan subdirectories
            for subdir in directory.iterdir():
                if subdir.is_dir():
                    project = self._analyze_project(subdir, project_type)
                    if project:
                        self.portfolio_data["projects"].append(project)
        else:
            # Scan as single project
            project = self._analyze_project(directory, project_type)
            if project:
                self.portfolio_data["projects"].append(project)

    def _analyze_project(self, project_path: Path, project_type: str) -> Dict[str, Any]:
        """Analyze a single project directory"""
        try:
            files = list(project_path.rglob("*"))
            code_files = [f for f in files if f.suffix in ['.py', '.ipynb', '.md']]
            
            if not code_files:
                return None
            
            # Get project metadata
            project = {
                "id": len(self.portfolio_data["projects"]) + 1,
                "title": self._generate_title(project_path.name),
                "type": project_type,
                "category": self._detect_category(code_files),
                "description": self._generate_description(project_path, code_files),
                "technologies": self._detect_technologies(code_files),
                "icon": self._get_project_icon(project_path.name, project_type),
                "path": str(project_path.relative_to(self.root_directory)),
                "files": [f.name for f in code_files[:5]],  # Limit to 5 files
                "last_modified": datetime.fromtimestamp(
                    max(f.stat().st_mtime for f in code_files)
                ).isoformat(),
                "links": self._generate_links(project_path)
            }
            
            return project
            
        except Exception as e:
            print(f"⚠️  Error analyzing {project_path.name}: {e}")
            return None

    def _generate_title(self, folder_name: str) -> str:
        """Generate a readable title from folder name"""
        # Remove common prefixes/suffixes
        title = folder_name.replace("Kaggle", "").replace("_", " ").strip()
        title = re.sub(r'^\d+_?', '', title)  # Remove leading numbers
        
        # Special cases
        title_mappings = {
            "SpaceshipTitanic": "Spaceship Titanic Competition",
            "Titanic": "Titanic Survival Prediction",
            "HousePricePrediction": "House Price Prediction",
            "Disaster_Tweets": "Disaster Tweet Classification",
            "COVID-19_Xray": "COVID-19 X-ray Classification",
            "Face_Recognition": "Face Recognition System",
            "CharacterImageIdentification": "Character Image Recognition"
        }
        
        return title_mappings.get(folder_name, title.title())

    def _detect_category(self, files: List[Path]) -> str:
        """Detect project category based on file content"""
        content = ""
        for file in files[:3]:  # Check first 3 files
            try:
                if file.suffix in ['.py', '.md'] and file.stat().st_size < 512 * 1024:  # Skip large files
                    file_content = file.read_text(encoding='utf-8', errors='ignore')
                    content += file_content.lower()[:5000]  # Limit content
            except Exception:
                continue
        
        # Category detection using config
        for category, config in self.category_mappings.items():
            keywords = config.get("keywords", [])
            if any(word in content for word in keywords):
                return category
        
        # Fallback category detection
        if any(word in content for word in ['cnn', 'computer vision', 'image', 'opencv']):
            return "Computer Vision"
        elif any(word in content for word in ['nlp', 'text', 'language', 'bert']):
            return "NLP"
        elif any(word in content for word in ['neural', 'deep learning', 'tensorflow', 'pytorch']):
            return "Deep Learning"
        elif any(word in content for word in ['regression', 'classification', 'xgboost']):
            return "Machine Learning"
        elif any(word in content for word in ['analysis', 'visualization', 'pandas']):
            return "Data Science"
        else:
            return "AI/ML"

    def _detect_technologies(self, files: List[Path]) -> List[str]:
        """Detect technologies used in the project"""
        technologies = set()
        content = ""
        
        # Read file contents (limit to first 5 files for performance)
        for file in files[:5]:
            try:
                if file.suffix in ['.py', '.ipynb'] and file.stat().st_size < 1024 * 1024:  # Skip files > 1MB
                    file_content = file.read_text(encoding='utf-8', errors='ignore')
                    content += file_content.lower()[:10000]  # Limit content length
            except Exception as e:
                print(f"⚠️  Could not read {file.name}: {e}")
                continue
        
        # Detect technologies
        for tech, patterns in self.tech_patterns.items():
            if any(pattern.lower() in content for pattern in patterns):
                technologies.add(tech)
        
        # Add file extension based technologies
        extensions = {f.suffix for f in files}
        if '.ipynb' in extensions:
            technologies.add("Jupyter")
        if '.py' in extensions:
            technologies.add("Python")
        
        return sorted(list(technologies))

    def _generate_description(self, project_path: Path, files: List[Path]) -> str:
        """Generate project description"""
        # Try to read README first
        readme_files = [f for f in files if 'readme' in f.name.lower()]
        if readme_files:
            try:
                content = readme_files[0].read_text(encoding='utf-8', errors='ignore')
                # Extract first paragraph
                lines = content.split('\n')
                for line in lines:
                    if len(line.strip()) > 50:
                        return line.strip()[:200] + "..."
            except:
                pass
        
        # Generate based on project name and type
        name = project_path.name.lower()
        descriptions = {
            "spaceship": "Kaggle competition using ensemble methods and advanced feature engineering to predict passenger transportation.",
            "titanic": "Classic Titanic dataset with advanced neural networks and ensemble methods.",
            "house": "Advanced regression techniques for house price prediction using feature engineering.",
            "disaster": "Natural Language Processing for disaster tweet classification using BERT and traditional ML.",
            "covid": "Deep learning model for COVID-19 detection from chest X-rays using CNN architectures.",
            "face": "Real-time face recognition system with deep learning and performance optimization.",
            "character": "CNN-based character recognition system for handwritten and printed characters."
        }
        
        for key, desc in descriptions.items():
            if key in name:
                return desc
        
        return f"AI/ML project focusing on {self._detect_category(files).lower()} with modern techniques and algorithms."

    def _get_project_icon(self, name: str, project_type: str) -> str:
        """Get appropriate icon for project"""
        name_lower = name.lower()
        
        icon_mappings = {
            "spaceship": "fas fa-rocket",
            "titanic": "fas fa-ship",
            "house": "fas fa-home",
            "disaster": "fas fa-exclamation-triangle",
            "covid": "fas fa-x-ray",
            "face": "fas fa-user-check",
            "character": "fas fa-font",
            "neural": "fas fa-brain",
            "kaggle": "fas fa-trophy",
            "learning": "fas fa-graduation-cap"
        }
        
        for key, icon in icon_mappings.items():
            if key in name_lower:
                return icon
        
        # Default icons by type
        type_icons = {
            "kaggle": "fas fa-trophy",
            "personal": "fas fa-code",
            "learning": "fas fa-book"
        }
        
        return type_icons.get(project_type, "fas fa-project-diagram")

    def _generate_links(self, project_path: Path) -> Dict[str, str]:
        """Generate project links"""
        links = {}
        
        # Get GitHub settings from config
        portfolio_settings = self.config.get("portfolio_settings", {})
        github_username = portfolio_settings.get("github_username", "yourusername")
        github_base_url = portfolio_settings.get("github_base_url", f"https://github.com/{github_username}")
        
        # Only add GitHub link if project has a .git directory (actual repository)
        if (project_path / '.git').exists():
            try:
                # Try to get remote URL from git config
                git_config = project_path / '.git' / 'config'
                if git_config.exists():
                    config_content = git_config.read_text()
                    # Extract GitHub URL from git config
                    import re
                    url_match = re.search(r'url = (.+)', config_content)
                    if url_match:
                        git_url = url_match.group(1)
                        if 'github.com' in git_url:
                            # Convert SSH to HTTPS if needed
                            if git_url.startswith('git@'):
                                git_url = git_url.replace('git@github.com:', 'https://github.com/')
                            if git_url.endswith('.git'):
                                git_url = git_url[:-4]
                            links["github"] = git_url
                        else:
                            links["github"] = git_url
            except:
                pass
        
        # Always add README/Documentation link for every project
        links["readme"] = f"#{project_path.name}-readme"
        
        # Check for live demo possibilities
        demo_files = [f for f in project_path.glob("*") if any(keyword in f.name.lower() 
                     for keyword in ['demo', 'app', 'streamlit', 'flask', 'fastapi', 'gradio'])]
        python_files = list(project_path.glob("*.py"))
        
        # Enhanced demo detection
        has_streamlit_app = any('streamlit' in f.name.lower() or 'app.py' == f.name.lower() 
                               for f in python_files)
        has_requirements = (project_path / 'requirements.txt').exists()
        has_main_py = any(f.name.lower() in ['main.py', 'app.py', 'run.py'] for f in python_files)
        
        if demo_files or has_streamlit_app or (has_main_py and has_requirements):
            project_name = project_path.name.lower().replace('_', '-').replace(' ', '-')
            # Generate potential demo URLs based on GitHub username
            if github_username != "yourusername":
                links["demo"] = f"https://{github_username}-{project_name}.streamlit.app"
            else:
                # Placeholder for local development
                links["demo"] = f"https://your-streamlit-app.streamlit.app"
        
        # Check for workflow/documentation
        workflow_files = [f for f in project_path.glob("*") if any(keyword in f.name.lower() 
                         for keyword in ['workflow', 'process', 'methodology', 'approach'])]
        readme_files = [f for f in project_path.glob("*") if f.name.lower().startswith('readme')]
        notebooks = list(project_path.glob("*.ipynb"))
        
        if workflow_files or readme_files or notebooks:
            links["workflow"] = f"#{project_path.name}-workflow"
        
        # Add Kaggle competition link if it's a Kaggle project
        if 'kaggle' in project_path.name.lower():
            competition_name = project_path.name.lower().replace('kaggle', '').replace('_', '').replace('-', '')
            if 'spaceship' in competition_name or 'titanic' in competition_name:
                if 'spaceship' in competition_name:
                    links["kaggle"] = "https://www.kaggle.com/competitions/spaceship-titanic"
                elif 'titanic' in competition_name and 'spaceship' not in competition_name:
                    links["kaggle"] = "https://www.kaggle.com/competitions/titanic"
        
        return links

    def _generate_stats(self):
        """Generate portfolio statistics"""
        projects = self.portfolio_data["projects"]
        
        self.portfolio_data["stats"] = {
            "total_projects": len(projects),
            "kaggle_projects": len([p for p in projects if p["type"] == "kaggle"]),
            "personal_projects": len([p for p in projects if p["type"] == "personal"]),
            "learning_projects": len([p for p in projects if p["type"] == "learning"]),
            "technologies": self._get_top_technologies(),
            "categories": self._get_categories_distribution()
        }

    def _get_top_technologies(self) -> List[str]:
        """Get most used technologies"""
        tech_count = {}
        for project in self.portfolio_data["projects"]:
            for tech in project["technologies"]:
                tech_count[tech] = tech_count.get(tech, 0) + 1
        
        return sorted(tech_count.keys(), key=tech_count.get, reverse=True)[:10]

    def _get_categories_distribution(self) -> Dict[str, int]:
        """Get distribution of project categories"""
        categories = {}
        for project in self.portfolio_data["projects"]:
            cat = project["category"]
            categories[cat] = categories.get(cat, 0) + 1
        return categories

    def _save_portfolio_data(self):
        """Save portfolio data to JSON file"""
        output_file = Path(__file__).parent / "portfolio_data.json"
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(self.portfolio_data, f, indent=2, ensure_ascii=False)
        print(f"💾 Portfolio data saved to {output_file}")

    def watch_for_changes(self):
        """Watch for file system changes and auto-update"""
        print("👀 Watching for changes... (Press Ctrl+C to stop)")
        last_scan = time.time()
        
        try:
            while True:
                time.sleep(5)  # Check every 5 seconds
                
                # Check if any files have been modified
                current_time = time.time()
                should_rescan = False
                
                for root, dirs, files in os.walk(self.root_directory):
                    for file in files:
                        file_path = Path(root) / file
                        if file_path.suffix in ['.py', '.ipynb', '.md']:
                            if file_path.stat().st_mtime > last_scan:
                                should_rescan = True
                                break
                    if should_rescan:
                        break
                
                if should_rescan:
                    print("🔄 Changes detected, rescanning...")
                    self.portfolio_data = {
                        "projects": [],
                        "stats": {},
                        "last_updated": datetime.now().isoformat()
                    }
                    self.scan_projects()
                    last_scan = current_time
                    
        except KeyboardInterrupt:
            print("\n👋 Stopped watching for changes")

def main():
    """Main function"""
    import argparse
    
    parser = argparse.ArgumentParser(description="AI Portfolio Scanner")
    parser.add_argument("--watch", action="store_true", help="Watch for changes and auto-update")
    parser.add_argument("--root", default="..", help="Root directory to scan")
    
    args = parser.parse_args()
    
    scanner = PortfolioScanner(args.root)
    scanner.scan_projects()
    
    if args.watch:
        scanner.watch_for_changes()

if __name__ == "__main__":
    main()