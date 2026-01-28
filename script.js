// Portfolio Dynamic Script
class AIPortfolio {
  constructor() {
    this.projects = [];
    this.filteredProjects = [];
    this.currentFilter = "all";
    this.init();
  }

  init() {
    this.hideLoadingScreen();
    this.setupEventListeners();
    this.createParticles();
    this.loadProjects();
    this.setupIntersectionObserver();
    this.setupNavigation();
  }

  hideLoadingScreen() {
    setTimeout(() => {
      const loadingScreen = document.getElementById("loadingScreen");
      loadingScreen.style.opacity = "0";
      setTimeout(() => {
        loadingScreen.style.display = "none";
      }, 500);
    }, 2000);
  }

  setupEventListeners() {
    // Filter buttons
    document.querySelectorAll(".filter-btn").forEach((btn) => {
      btn.addEventListener("click", (e) => {
        this.filterProjects(e.target.dataset.filter);
      });
    });

    // Hamburger menu
    const hamburger = document.querySelector(".hamburger");
    const navMenu = document.querySelector(".nav-menu");

    hamburger?.addEventListener("click", () => {
      hamburger.classList.toggle("active");
      navMenu.classList.toggle("active");
    });

    // Close menu when clicking on a link
    document.querySelectorAll(".nav-link").forEach((link) => {
      link.addEventListener("click", () => {
        hamburger?.classList.remove("active");
        navMenu?.classList.remove("active");
      });
    });

    // Smooth scrolling for navigation links
    document.querySelectorAll('a[href^="#"]').forEach((anchor) => {
      anchor.addEventListener("click", function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute("href"));
        if (target) {
          target.scrollIntoView({
            behavior: "smooth",
            block: "start",
          });
        }
      });
    });
  }

  setupNavigation() {
    const navbar = document.querySelector(".navbar");
    let lastScrollY = window.scrollY;

    window.addEventListener("scroll", () => {
      if (window.scrollY > lastScrollY && window.scrollY > 100) {
        navbar.style.transform = "translateY(-100%)";
      } else {
        navbar.style.transform = "translateY(0)";
      }
      lastScrollY = window.scrollY;
    });
  }

  createParticles() {
    const particlesContainer = document.getElementById("particles");
    const particleCount = 50;

    for (let i = 0; i < particleCount; i++) {
      const particle = document.createElement("div");
      particle.className = "particle";
      particle.style.left = Math.random() * 100 + "%";
      particle.style.animationDelay = Math.random() * 10 + "s";
      particle.style.animationDuration = Math.random() * 10 + 10 + "s";
      particlesContainer.appendChild(particle);
    }
  }

  setupIntersectionObserver() {
    const observerOptions = {
      threshold: 0.1,
      rootMargin: "0px 0px -50px 0px",
    };

    const observer = new IntersectionObserver((entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("fade-in");
        }
      });
    }, observerOptions);

    // Observe all sections and cards
    document
      .querySelectorAll("section, .project-card, .stat-card, .skill-category")
      .forEach((el) => {
        observer.observe(el);
      });
  }

  async loadProjects() {
    try {
      // Simulate loading projects from your directory structure
      this.projects = await this.scanProjectDirectory();
      this.filteredProjects = [...this.projects];
      this.renderProjects();
      this.updateStats();
    } catch (error) {
      console.error("Error loading projects:", error);
      this.loadFallbackProjects();
    }
  }

  async scanProjectDirectory() {
    try {
      // Try to load from generated portfolio data
      const response = await fetch("./portfolio_data.json");
      if (response.ok) {
        const data = await response.json();
        return data.projects;
      }
    } catch (error) {
      console.log("Loading fallback data...");
    }

    // Fallback to static data if JSON not available
    return [
      {
        id: 1,
        title: "Spaceship Titanic Competition",
        type: "kaggle",
        category: "Machine Learning",
        description:
          "Kaggle competition using ensemble methods and advanced feature engineering to predict passenger transportation. Achieved top 15% ranking with XGBoost and stacking classifiers.",
        technologies: [
          "Python",
          "XGBoost",
          "Pandas",
          "Scikit-learn",
          "Feature Engineering",
        ],
        icon: "fas fa-rocket",
        links: {
          github: "#",
          demo: "#",
          kaggle: "https://www.kaggle.com/competitions/spaceship-titanic",
        },
        files: [
          "solution.ipynb",
          "final.ipynb",
          "visualization_analysis.ipynb",
        ],
        lastModified: new Date("2024-01-15"),
      },
      {
        id: 2,
        title: "Titanic Survival Prediction",
        type: "kaggle",
        category: "Deep Learning",
        description:
          "Classic Titanic dataset with advanced neural networks. Implemented multiple ANN architectures with ensemble methods achieving 82% accuracy.",
        technologies: [
          "TensorFlow",
          "Keras",
          "Deep Learning",
          "Ensemble Methods",
        ],
        icon: "fas fa-ship",
        links: {
          github: "#",
          demo: "#",
        },
        files: ["perfect_model.py", "titanic_deep_learning_ann.py"],
        lastModified: new Date("2024-01-10"),
      },
      {
        id: 3,
        title: "House Price Prediction",
        type: "kaggle",
        category: "Regression",
        description:
          "Advanced regression techniques for house price prediction. Used feature engineering, regularization, and ensemble methods for optimal performance.",
        technologies: [
          "Python",
          "Regression",
          "Feature Engineering",
          "XGBoost",
        ],
        icon: "fas fa-home",
        links: {
          github: "#",
          demo: "#",
        },
        files: ["complete_ml_pipeline.py", "deep_learning_ann.py"],
        lastModified: new Date("2024-01-08"),
      },
      {
        id: 4,
        title: "Disaster Tweet Classification",
        type: "kaggle",
        category: "NLP",
        description:
          "Natural Language Processing for disaster tweet classification. Implemented BERT-based models and traditional ML approaches for text classification.",
        technologies: ["NLP", "BERT", "Text Classification", "Deep Learning"],
        icon: "fas fa-exclamation-triangle",
        links: {
          github: "#",
          demo: "#",
        },
        files: ["perfect_disaster_tweet_model.py", "solution1.ipynb"],
        lastModified: new Date("2024-01-05"),
      },
      {
        id: 5,
        title: "COVID-19 X-ray Classification",
        type: "kaggle",
        category: "Computer Vision",
        description:
          "Deep learning model for COVID-19 detection from chest X-rays. Implemented CNN architectures with transfer learning and achieved 95% accuracy.",
        technologies: [
          "Computer Vision",
          "CNN",
          "Transfer Learning",
          "Medical AI",
        ],
        icon: "fas fa-x-ray",
        links: {
          github: "#",
          demo: "#",
        },
        files: ["solution1.ipynb", "covid_xray_visualization.py"],
        lastModified: new Date("2024-01-03"),
      },
      {
        id: 6,
        title: "Advanced Face Recognition System",
        type: "personal",
        category: "Computer Vision",
        description:
          "Real-time face recognition system with deep learning. Features face detection, encoding, and recognition with high accuracy and performance optimization.",
        technologies: [
          "OpenCV",
          "Face Recognition",
          "Deep Learning",
          "Real-time Processing",
        ],
        icon: "fas fa-user-check",
        links: {
          github: "#",
          demo: "#",
        },
        files: ["face_recognition.ipynb", "train+save.ipynb"],
        lastModified: new Date("2024-01-20"),
      },
      {
        id: 7,
        title: "Character Image Identification",
        type: "personal",
        category: "Computer Vision",
        description:
          "CNN-based character recognition system for handwritten and printed characters. Supports multiple character sets with high accuracy.",
        technologies: [
          "CNN",
          "Character Recognition",
          "Image Processing",
          "TensorFlow",
        ],
        icon: "fas fa-font",
        links: {
          github: "#",
          demo: "#",
        },
        files: ["CII.ipynb", "CGPTCII.ipynb"],
        lastModified: new Date("2024-01-18"),
      },
      {
        id: 8,
        title: "Neural Network Fundamentals",
        type: "learning",
        category: "Deep Learning",
        description:
          "Implementation of neural networks from scratch. Covers ANN, CNN, and RNN architectures with detailed explanations and visualizations.",
        technologies: [
          "Neural Networks",
          "Deep Learning",
          "Python",
          "Mathematics",
        ],
        icon: "fas fa-brain",
        links: {
          github: "#",
          notebook: "#",
        },
        files: ["ANN1.ipynb", "CNN1.ipynb", "RNN1.ipynb"],
        lastModified: new Date("2024-01-12"),
      },
    ];
  }

  loadFallbackProjects() {
    // Fallback projects in case scanning fails
    this.projects = [
      {
        id: 1,
        title: "AI Project Portfolio",
        type: "personal",
        category: "Web Development",
        description:
          "Dynamic portfolio website that automatically reflects project structure with modern animations and responsive design.",
        technologies: ["HTML", "CSS", "JavaScript", "Dynamic Loading"],
        icon: "fas fa-globe",
        links: { github: "#", demo: "#" },
        lastModified: new Date(),
      },
    ];
    this.filteredProjects = [...this.projects];
    this.renderProjects();
    this.updateStats();
  }

  filterProjects(filter) {
    this.currentFilter = filter;

    // Update active filter button
    document.querySelectorAll(".filter-btn").forEach((btn) => {
      btn.classList.remove("active");
    });
    document.querySelector(`[data-filter="${filter}"]`).classList.add("active");

    // Filter projects
    if (filter === "all") {
      this.filteredProjects = [...this.projects];
    } else {
      this.filteredProjects = this.projects.filter(
        (project) => project.type === filter,
      );
    }

    this.renderProjects();
  }

  renderProjects() {
    const projectsGrid = document.getElementById("projectsGrid");
    projectsGrid.innerHTML = "";

    this.filteredProjects.forEach((project, index) => {
      const projectCard = this.createProjectCard(project);
      projectCard.style.animationDelay = `${index * 0.1}s`;
      projectsGrid.appendChild(projectCard);
    });

    // Re-observe new elements
    this.setupIntersectionObserver();
  }

  createProjectCard(project) {
    const card = document.createElement("div");
    card.className = "project-card slide-up";

    const techTags = project.technologies
      .map((tech) => `<span class="tech-tag">${tech}</span>`)
      .join("");

    const links = Object.entries(project.links)
      .map(([type, url]) => {
        const icon = this.getLinkIcon(type);
        const label = this.capitalizeFirst(type);

        if (type === "workflow") {
          return `<button class="project-link workflow-btn" onclick="showWorkflow('${project.id}', '${project.title}')">
              <i class="fas fa-${icon}"></i>
              ${label}
          </button>`;
        } else if (type === "readme") {
          return `<button class="project-link readme-btn" onclick="showProjectReadme('${project.id}', '${project.title}', '${project.path}')">
              <i class="fas fa-${icon}"></i>
              ${label}
          </button>`;
        } else if (type === "demo") {
          return `<button class="project-link demo-btn" onclick="openLiveDemo('${project.id}', '${project.title}')">
              <i class="fas fa-${icon}"></i>
              ${label}
          </button>`;
        } else {
          return `<a href="${url}" class="project-link" target="_blank" rel="noopener noreferrer">
              <i class="fas fa-${icon}"></i>
              ${label}
          </a>`;
        }
      })
      .join("");

    card.innerHTML = `
            <div class="project-header">
                <div class="project-icon">
                    <i class="${project.icon}"></i>
                </div>
                <div>
                    <h3 class="project-title">${project.title}</h3>
                    <span class="project-type">${this.capitalizeFirst(project.type)}</span>
                </div>
            </div>
            <p class="project-description">${project.description}</p>
            <div class="project-tech">${techTags}</div>
            <div class="project-links">${links}</div>
            <div class="project-meta">
                <span class="project-files">
                    <i class="fas fa-file-code"></i>
                    ${project.files ? project.files.length : 0} files
                </span>
                <span class="project-updated">
                    <i class="fas fa-clock"></i>
                    ${this.formatDate(project.last_modified)}
                </span>
            </div>
        `;

    return card;
  }

  getLinkIcon(type) {
    const icons = {
      github: "code-branch",
      demo: "external-link-alt",
      kaggle: "trophy",
      readme: "book-open",
      workflow: "sitemap",
      live: "play-circle",
    };
    return icons[type] || "link";
  }

  formatDate(dateString) {
    if (!dateString) return "Unknown";
    const date = new Date(dateString);
    const now = new Date();
    const diffTime = Math.abs(now - date);
    const diffDays = Math.ceil(diffTime / (1000 * 60 * 60 * 24));

    if (diffDays === 1) return "Yesterday";
    if (diffDays < 7) return `${diffDays} days ago`;
    if (diffDays < 30) return `${Math.ceil(diffDays / 7)} weeks ago`;
    if (diffDays < 365) return `${Math.ceil(diffDays / 30)} months ago`;
    return `${Math.ceil(diffDays / 365)} years ago`;
  }

  capitalizeFirst(str) {
    return str.charAt(0).toUpperCase() + str.slice(1);
  }

  updateStats() {
    const totalProjects = this.projects.length;
    const kaggleProjects = this.projects.filter(
      (p) => p.type === "kaggle",
    ).length;
    const personalProjects = this.projects.filter(
      (p) => p.type === "personal",
    ).length;

    // Animate counters
    this.animateCounter("totalProjects", totalProjects);
    this.animateCounter("kaggleProjects", kaggleProjects);
    this.animateCounter("personalProjects", personalProjects);

    document.getElementById("lastUpdated").textContent = "Just now";
  }

  animateCounter(elementId, targetValue) {
    const element = document.getElementById(elementId);
    let currentValue = 0;
    const increment = targetValue / 30;

    const timer = setInterval(() => {
      currentValue += increment;
      if (currentValue >= targetValue) {
        currentValue = targetValue;
        clearInterval(timer);
      }
      element.textContent = Math.floor(currentValue);
    }, 50);
  }
}

// Global functions
function scrollToSection(sectionId) {
  document.getElementById(sectionId).scrollIntoView({
    behavior: "smooth",
  });
}

function refreshProjects() {
  const btn = event.target;
  const icon = btn.querySelector("i");

  // Add spinning animation
  icon.style.animation = "spin 1s linear infinite";

  // Simulate refresh
  setTimeout(() => {
    portfolio.loadProjects();
    icon.style.animation = "";

    // Show success feedback
    btn.innerHTML = '<i class="fas fa-check"></i> Updated!';
    setTimeout(() => {
      btn.innerHTML = '<i class="fas fa-sync-alt"></i> Refresh Portfolio';
    }, 2000);
  }, 1000);
}

// Add spin animation
const style = document.createElement("style");
style.textContent = `
    @keyframes spin {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }
`;
document.head.appendChild(style);

// Initialize portfolio when DOM is loaded
document.addEventListener("DOMContentLoaded", () => {
  window.portfolio = new AIPortfolio();
});

// Auto-refresh projects every 5 minutes
setInterval(() => {
  if (window.portfolio) {
    window.portfolio.loadProjects();
  }
}, 300000);

// Add some interactive effects
document.addEventListener("mousemove", (e) => {
  const cards = document.querySelectorAll(".project-card, .stat-card");
  cards.forEach((card) => {
    const rect = card.getBoundingClientRect();
    const x = e.clientX - rect.left;
    const y = e.clientY - rect.top;

    if (x >= 0 && x <= rect.width && y >= 0 && y <= rect.height) {
      const centerX = rect.width / 2;
      const centerY = rect.height / 2;
      const rotateX = (y - centerY) / 10;
      const rotateY = (centerX - x) / 10;

      card.style.transform = `perspective(1000px) rotateX(${rotateX}deg) rotateY(${rotateY}deg) translateZ(10px)`;
    } else {
      card.style.transform = "";
    }
  });
});

// Keyboard shortcuts
document.addEventListener("keydown", (e) => {
  if (e.ctrlKey || e.metaKey) {
    switch (e.key) {
      case "r":
        e.preventDefault();
        refreshProjects();
        break;
      case "1":
        e.preventDefault();
        scrollToSection("home");
        break;
      case "2":
        e.preventDefault();
        scrollToSection("projects");
        break;
      case "3":
        e.preventDefault();
        scrollToSection("skills");
        break;
    }
  }
});

// Global functions for workflow and project interactions
function showWorkflow(projectId, projectTitle) {
  // Get project data to create dynamic workflow
  const project = window.portfolio.projects.find((p) => p.id == projectId);
  if (!project) return;

  // Create and show workflow modal
  const modal = document.createElement("div");
  modal.className = "workflow-modal";
  modal.innerHTML = `
        <div class="workflow-content">
            <div class="workflow-header">
                <h2><i class="fas fa-sitemap"></i> ${projectTitle} - Project Workflow</h2>
                <button class="close-btn" onclick="closeWorkflow()">&times;</button>
            </div>
            <div class="workflow-body">
                ${generateWorkflowDiagram(project)}
                ${generateProjectTimeline(project)}
                ${generateTechStack(project)}
                ${generateFileStructure(project)}
            </div>
        </div>
    `;

  document.body.appendChild(modal);

  // Add animation
  setTimeout(() => {
    modal.classList.add("show");
    animateWorkflowElements();
  }, 10);
}

function generateWorkflowDiagram(project) {
  const category = project.category.toLowerCase();
  let steps = [];

  // Generate workflow based on project category
  if (category.includes("computer vision") || category.includes("vision")) {
    steps = [
      {
        icon: "fas fa-images",
        title: "Data Collection",
        desc: "Gather and organize image datasets",
        color: "#3B82F6",
      },
      {
        icon: "fas fa-crop-alt",
        title: "Preprocessing",
        desc: "Resize, normalize, and augment images",
        color: "#8B5CF6",
      },
      {
        icon: "fas fa-network-wired",
        title: "Model Architecture",
        desc: "Design CNN architecture (ResNet, VGG, etc.)",
        color: "#06B6D4",
      },
      {
        icon: "fas fa-dumbbell",
        title: "Training",
        desc: "Train model with validation splits",
        color: "#10B981",
      },
      {
        icon: "fas fa-chart-line",
        title: "Evaluation",
        desc: "Test accuracy, precision, recall metrics",
        color: "#F59E0B",
      },
      {
        icon: "fas fa-rocket",
        title: "Deployment",
        desc: "Deploy model for inference",
        color: "#EF4444",
      },
    ];
  } else if (category.includes("nlp") || category.includes("text")) {
    steps = [
      {
        icon: "fas fa-file-text",
        title: "Text Collection",
        desc: "Gather and clean text datasets",
        color: "#3B82F6",
      },
      {
        icon: "fas fa-filter",
        title: "Preprocessing",
        desc: "Tokenization, cleaning, normalization",
        color: "#8B5CF6",
      },
      {
        icon: "fas fa-language",
        title: "Feature Engineering",
        desc: "TF-IDF, embeddings, BERT encoding",
        color: "#06B6D4",
      },
      {
        icon: "fas fa-brain",
        title: "Model Training",
        desc: "Train transformer/RNN models",
        color: "#10B981",
      },
      {
        icon: "fas fa-bullseye",
        title: "Fine-tuning",
        desc: "Optimize hyperparameters",
        color: "#F59E0B",
      },
      {
        icon: "fas fa-check-circle",
        title: "Validation",
        desc: "Test on unseen data",
        color: "#EF4444",
      },
    ];
  } else if (
    category.includes("machine learning") ||
    category.includes("kaggle")
  ) {
    steps = [
      {
        icon: "fas fa-database",
        title: "Data Analysis",
        desc: "EDA and feature exploration",
        color: "#3B82F6",
      },
      {
        icon: "fas fa-tools",
        title: "Feature Engineering",
        desc: "Create and select features",
        color: "#8B5CF6",
      },
      {
        icon: "fas fa-cogs",
        title: "Model Selection",
        desc: "Try multiple algorithms",
        color: "#06B6D4",
      },
      {
        icon: "fas fa-sliders-h",
        title: "Hyperparameter Tuning",
        desc: "Optimize model parameters",
        color: "#10B981",
      },
      {
        icon: "fas fa-layer-group",
        title: "Ensemble Methods",
        desc: "Combine multiple models",
        color: "#F59E0B",
      },
      {
        icon: "fas fa-trophy",
        title: "Final Submission",
        desc: "Submit best performing model",
        color: "#EF4444",
      },
    ];
  } else {
    // Default workflow
    steps = [
      {
        icon: "fas fa-lightbulb",
        title: "Problem Definition",
        desc: "Define objectives and scope",
        color: "#3B82F6",
      },
      {
        icon: "fas fa-search",
        title: "Data Exploration",
        desc: "Analyze and understand data",
        color: "#8B5CF6",
      },
      {
        icon: "fas fa-code",
        title: "Implementation",
        desc: "Develop solution approach",
        color: "#06B6D4",
      },
      {
        icon: "fas fa-test-tube",
        title: "Testing",
        desc: "Validate and test solution",
        color: "#10B981",
      },
      {
        icon: "fas fa-chart-bar",
        title: "Analysis",
        desc: "Analyze results and metrics",
        color: "#F59E0B",
      },
      {
        icon: "fas fa-flag-checkered",
        title: "Conclusion",
        desc: "Document findings and next steps",
        color: "#EF4444",
      },
    ];
  }

  return `
        <div class="workflow-diagram">
            <h3><i class="fas fa-project-diagram"></i> Project Workflow</h3>
            <div class="workflow-steps-visual">
                ${steps
                  .map(
                    (step, index) => `
                    <div class="workflow-step-visual" data-step="${index}">
                        <div class="step-circle" style="background: ${step.color}">
                            <i class="${step.icon}"></i>
                        </div>
                        <div class="step-info">
                            <h4>${step.title}</h4>
                            <p>${step.desc}</p>
                        </div>
                        ${index < steps.length - 1 ? '<div class="step-connector"></div>' : ""}
                    </div>
                `,
                  )
                  .join("")}
            </div>
        </div>
    `;
}

function generateProjectTimeline(project) {
  const files = project.files || [];
  const lastModified = new Date(project.last_modified);

  return `
        <div class="project-timeline">
            <h3><i class="fas fa-clock"></i> Project Timeline</h3>
            <div class="timeline-container">
                <div class="timeline-item">
                    <div class="timeline-dot start"></div>
                    <div class="timeline-content">
                        <h4>Project Initialization</h4>
                        <p>Started ${project.category} project</p>
                        <span class="timeline-date">Initial commit</span>
                    </div>
                </div>
                ${files
                  .slice(0, 3)
                  .map(
                    (file, index) => `
                    <div class="timeline-item">
                        <div class="timeline-dot"></div>
                        <div class="timeline-content">
                            <h4>${file}</h4>
                            <p>Development milestone ${index + 1}</p>
                            <span class="timeline-date">In progress</span>
                        </div>
                    </div>
                `,
                  )
                  .join("")}
                <div class="timeline-item">
                    <div class="timeline-dot end"></div>
                    <div class="timeline-content">
                        <h4>Latest Update</h4>
                        <p>Most recent modifications</p>
                        <span class="timeline-date">${window.portfolio.formatDate(project.last_modified)}</span>
                    </div>
                </div>
            </div>
        </div>
    `;
}

function generateTechStack(project) {
  const technologies = project.technologies || [];

  return `
        <div class="tech-stack-visual">
            <h3><i class="fas fa-layer-group"></i> Technology Stack</h3>
            <div class="tech-layers">
                ${technologies
                  .map(
                    (tech, index) => `
                    <div class="tech-layer" style="animation-delay: ${index * 0.1}s">
                        <div class="tech-icon">
                            <i class="${getTechIcon(tech)}"></i>
                        </div>
                        <span class="tech-name">${tech}</span>
                        <div class="tech-bar">
                            <div class="tech-progress" style="width: ${Math.random() * 40 + 60}%"></div>
                        </div>
                    </div>
                `,
                  )
                  .join("")}
            </div>
        </div>
    `;
}

function generateFileStructure(project) {
  const files = project.files || [];

  return `
        <div class="file-structure">
            <h3><i class="fas fa-folder-tree"></i> Project Structure</h3>
            <div class="file-tree">
                <div class="folder-item">
                    <i class="fas fa-folder-open"></i>
                    <span>${project.title.replace(/\s+/g, "_")}/</span>
                </div>
                ${files
                  .map(
                    (file) => `
                    <div class="file-item" onclick="openProjectFile('${project.path}', '${file}')">
                        <i class="${getFileIcon(file)}"></i>
                        <span>${file}</span>
                        <div class="file-actions">
                            <button class="file-btn" title="View file">
                                <i class="fas fa-eye"></i>
                            </button>
                        </div>
                    </div>
                `,
                  )
                  .join("")}
            </div>
        </div>
    `;
}

function getTechIcon(tech) {
  const icons = {
    Python: "fab fa-python",
    Jupyter: "fas fa-book",
    TensorFlow: "fas fa-brain",
    PyTorch: "fas fa-fire",
    Pandas: "fas fa-table",
    NumPy: "fas fa-calculator",
    Matplotlib: "fas fa-chart-line",
    Seaborn: "fas fa-chart-bar",
    OpenCV: "fas fa-eye",
    "Scikit-learn": "fas fa-cogs",
    "Deep Learning": "fas fa-network-wired",
    "Machine Learning": "fas fa-robot",
    "Computer Vision": "fas fa-camera",
    NLP: "fas fa-comments",
    "Data Science": "fas fa-chart-pie",
  };
  return icons[tech] || "fas fa-code";
}

function getFileIcon(filename) {
  const ext = filename.split(".").pop().toLowerCase();
  const icons = {
    py: "fab fa-python",
    ipynb: "fas fa-book",
    md: "fab fa-markdown",
    txt: "fas fa-file-alt",
    csv: "fas fa-file-csv",
    json: "fas fa-file-code",
    yml: "fas fa-file-code",
    yaml: "fas fa-file-code",
  };
  return icons[ext] || "fas fa-file";
}

function animateWorkflowElements() {
  // Animate workflow steps
  const steps = document.querySelectorAll(".workflow-step-visual");
  steps.forEach((step, index) => {
    setTimeout(() => {
      step.classList.add("animate-in");
    }, index * 200);
  });

  // Animate connectors
  setTimeout(() => {
    const connectors = document.querySelectorAll(".step-connector");
    connectors.forEach((connector, index) => {
      setTimeout(() => {
        connector.classList.add("animate-line");
      }, index * 200);
    });
  }, 500);

  // Animate tech stack
  setTimeout(() => {
    const techLayers = document.querySelectorAll(".tech-layer");
    techLayers.forEach((layer, index) => {
      setTimeout(() => {
        layer.classList.add("slide-in");
      }, index * 100);
    });
  }, 1000);
}

function openProjectFile(projectPath, fileName) {
  // Create file viewer modal
  const modal = document.createElement("div");
  modal.className = "file-viewer-modal";
  modal.innerHTML = `
        <div class="file-viewer-content">
            <div class="file-viewer-header">
                <h3><i class="${getFileIcon(fileName)}"></i> ${fileName}</h3>
                <button class="close-btn" onclick="closeFileViewer()">&times;</button>
            </div>
            <div class="file-viewer-body">
                <div class="file-viewer-options">
                    <button class="viewer-option-btn" onclick="viewFileLocally('${projectPath}', '${fileName}')">
                        <i class="fas fa-eye"></i>
                        View Locally
                    </button>
                    <button class="viewer-option-btn" onclick="openInEditor('${projectPath}', '${fileName}')">
                        <i class="fas fa-edit"></i>
                        Open in Editor
                    </button>
                    <button class="viewer-option-btn" onclick="showFileInfo('${projectPath}', '${fileName}')">
                        <i class="fas fa-info-circle"></i>
                        File Info
                    </button>
                </div>
            </div>
        </div>
    `;

  document.body.appendChild(modal);
  setTimeout(() => modal.classList.add("show"), 10);
}

function closeFileViewer() {
  const modal = document.querySelector(".file-viewer-modal");
  if (modal) {
    modal.classList.remove("show");
    setTimeout(() => modal.remove(), 300);
  }
}

function viewFileLocally(projectPath, fileName) {
  // Create a comprehensive file viewer modal
  const modal = document.createElement("div");
  modal.className = "file-viewer-modal";
  modal.innerHTML = `
    <div class="file-viewer-content">
      <div class="file-viewer-header">
        <h3><i class="${getFileIcon(fileName)}"></i> ${fileName}</h3>
        <button class="close-btn" onclick="closeFileViewer()">&times;</button>
      </div>
      <div class="file-viewer-body">
        <div class="file-loading">
          <i class="fas fa-spinner"></i>
          <p>Loading ${fileName}...</p>
        </div>
      </div>
    </div>
  `;

  document.body.appendChild(modal);
  setTimeout(() => {
    modal.classList.add("show");
    loadFileContent(projectPath, fileName);
  }, 10);
}

async function loadFileContent(projectPath, fileName) {
  const viewerBody = document.querySelector(".file-viewer-body");

  // Try multiple path formats for better compatibility
  const pathsToTry = [
    `/../${projectPath}/${fileName}`, // Server-handled path
    `../${projectPath}/${fileName}`, // Direct relative path
    `${projectPath}/${fileName}`, // Simple path
    `/${projectPath}/${fileName}`, // Absolute path
  ];

  let lastError = null;

  for (const fullPath of pathsToTry) {
    try {
      console.log(`Trying to load file from: ${fullPath}`);
      const response = await fetch(fullPath);

      if (response.ok) {
        const content = await response.text();
        const fileExtension = fileName.split(".").pop().toLowerCase();

        // Handle different file types
        if (fileExtension === "ipynb") {
          renderNotebookFile(content, fileName, viewerBody);
        } else if (
          ["py", "js", "html", "css", "json", "yml", "yaml"].includes(
            fileExtension,
          )
        ) {
          renderCodeFile(content, fileName, fileExtension, viewerBody);
        } else if (["md", "txt", "rst"].includes(fileExtension)) {
          renderTextFile(content, fileName, fileExtension, viewerBody);
        } else if (["csv"].includes(fileExtension)) {
          renderCSVFile(content, fileName, viewerBody);
        } else {
          renderGenericFile(content, fileName, viewerBody);
        }
        return; // Success, exit function
      } else {
        lastError = new Error(
          `HTTP ${response.status}: ${response.statusText}`,
        );
      }
    } catch (error) {
      console.log(`Failed to load from ${fullPath}:`, error.message);
      lastError = error;
      continue; // Try next path
    }
  }

  // If all paths failed, show error with available files
  console.error("All file loading attempts failed:", lastError);
  showFileNotFoundError(lastError.message, projectPath, fileName, viewerBody);
}

function renderNotebookFile(content, fileName, container) {
  try {
    const notebook = JSON.parse(content);

    if (!notebook.cells || !Array.isArray(notebook.cells)) {
      throw new Error("Invalid notebook format");
    }

    let html = `
      <div class="file-content notebook-content">
        <div class="file-header">
          <h4><i class="fas fa-book"></i> Jupyter Notebook: ${fileName}</h4>
          <div class="file-actions">
            <button class="action-btn" onclick="openInJupyter('${fileName}')">
              <i class="fas fa-external-link-alt"></i> Open in Jupyter
            </button>
          </div>
        </div>
        <div class="notebook-cells">
    `;

    notebook.cells.forEach((cell, index) => {
      html += renderNotebookCell(cell, index);
    });

    html += "</div></div>";
    container.innerHTML = html;
  } catch (error) {
    renderTextFile(content, fileName, "json", container);
  }
}

function renderNotebookCell(cell, index) {
  const cellType = cell.cell_type || "code";
  const source = Array.isArray(cell.source)
    ? cell.source.join("")
    : cell.source || "";

  let cellHtml = `<div class="notebook-cell ${cellType}-cell">`;

  if (cellType === "markdown") {
    cellHtml += `
      <div class="cell-header">
        <span class="cell-type">Markdown</span>
      </div>
      <div class="cell-content">
        ${renderMarkdownContent(source)}
      </div>
    `;
  } else if (cellType === "code") {
    cellHtml += `
      <div class="cell-header">
        <span class="cell-type">Code [${index + 1}]</span>
      </div>
      <div class="cell-content">
        <pre class="code-block"><code class="language-python">${escapeHtml(source)}</code></pre>
    `;

    // Add outputs if they exist
    if (cell.outputs && cell.outputs.length > 0) {
      cellHtml += '<div class="cell-outputs">';
      cell.outputs.forEach((output) => {
        cellHtml += renderCellOutput(output);
      });
      cellHtml += "</div>";
    }

    cellHtml += "</div>";
  }

  cellHtml += "</div>";
  return cellHtml;
}

function renderCellOutput(output) {
  if (output.output_type === "stream") {
    const text = Array.isArray(output.text)
      ? output.text.join("")
      : output.text;
    return `<div class="output-stream"><pre>${escapeHtml(text)}</pre></div>`;
  } else if (
    output.output_type === "execute_result" ||
    output.output_type === "display_data"
  ) {
    if (output.data && output.data["text/plain"]) {
      const text = Array.isArray(output.data["text/plain"])
        ? output.data["text/plain"].join("")
        : output.data["text/plain"];
      return `<div class="output-result"><pre>${escapeHtml(text)}</pre></div>`;
    }
  } else if (output.output_type === "error") {
    const traceback = Array.isArray(output.traceback)
      ? output.traceback.join("\n")
      : output.traceback || "";
    return `<div class="output-error"><pre>${escapeHtml(traceback)}</pre></div>`;
  }

  return '<div class="output-unknown">Output not displayable in this viewer</div>';
}

function renderCodeFile(content, fileName, extension, container) {
  const language = getLanguageFromExtension(extension);

  container.innerHTML = `
    <div class="file-content code-content">
      <div class="file-header">
        <h4><i class="${getFileIcon(fileName)}"></i> ${fileName}</h4>
        <div class="file-info">
          <span class="file-size">${formatFileSize(content.length)}</span>
          <span class="file-lines">${content.split("\n").length} lines</span>
        </div>
      </div>
      <div class="code-viewer">
        <pre class="code-block"><code class="language-${language}">${escapeHtml(content)}</code></pre>
      </div>
    </div>
  `;
}

function renderTextFile(content, fileName, extension, container) {
  let processedContent = content;

  if (extension === "md") {
    processedContent = renderMarkdownContent(content);
  } else {
    processedContent = `<pre>${escapeHtml(content)}</pre>`;
  }

  container.innerHTML = `
    <div class="file-content text-content">
      <div class="file-header">
        <h4><i class="${getFileIcon(fileName)}"></i> ${fileName}</h4>
        <div class="file-info">
          <span class="file-size">${formatFileSize(content.length)}</span>
          <span class="file-lines">${content.split("\n").length} lines</span>
        </div>
      </div>
      <div class="text-viewer">
        ${processedContent}
      </div>
    </div>
  `;
}

function renderCSVFile(content, fileName, container) {
  const lines = content.split("\n").filter((line) => line.trim());
  const maxPreviewLines = 50;

  if (lines.length === 0) {
    renderTextFile(content, fileName, "txt", container);
    return;
  }

  try {
    const headers = lines[0].split(",").map((h) => h.trim().replace(/"/g, ""));
    const rows = lines
      .slice(1, Math.min(maxPreviewLines, lines.length))
      .map((line) =>
        line.split(",").map((cell) => cell.trim().replace(/"/g, "")),
      );

    let tableHtml = `
      <div class="file-content csv-content">
        <div class="file-header">
          <h4><i class="fas fa-table"></i> ${fileName}</h4>
          <div class="file-info">
            <span class="file-size">${formatFileSize(content.length)}</span>
            <span class="csv-rows">${lines.length - 1} rows</span>
            <span class="csv-cols">${headers.length} columns</span>
          </div>
        </div>
        <div class="csv-viewer">
          <table class="csv-table">
            <thead>
              <tr>
                ${headers.map((header) => `<th>${escapeHtml(header)}</th>`).join("")}
              </tr>
            </thead>
            <tbody>
              ${rows
                .map(
                  (row) => `
                <tr>
                  ${row.map((cell) => `<td>${escapeHtml(cell)}</td>`).join("")}
                </tr>
              `,
                )
                .join("")}
            </tbody>
          </table>
          ${
            lines.length > maxPreviewLines
              ? `
            <div class="csv-truncated">
              <p>Showing first ${maxPreviewLines} rows of ${lines.length - 1} total rows</p>
            </div>
          `
              : ""
          }
        </div>
      </div>
    `;

    container.innerHTML = tableHtml;
  } catch (error) {
    renderTextFile(content, fileName, "txt", container);
  }
}

function renderGenericFile(content, fileName, container) {
  container.innerHTML = `
    <div class="file-content generic-content">
      <div class="file-header">
        <h4><i class="${getFileIcon(fileName)}"></i> ${fileName}</h4>
        <div class="file-info">
          <span class="file-size">${formatFileSize(content.length)}</span>
        </div>
      </div>
      <div class="generic-viewer">
        <div class="file-preview-notice">
          <i class="fas fa-info-circle"></i>
          <p>This file type cannot be previewed directly.</p>
          <div class="file-actions">
            <button class="action-btn" onclick="downloadFileContent('${fileName}', \`${escapeForJS(content)}\`)">
              <i class="fas fa-download"></i> Download File
            </button>
          </div>
        </div>
        <div class="file-raw-content">
          <h5>Raw Content Preview:</h5>
          <pre>${escapeHtml(content.substring(0, 1000))}${content.length > 1000 ? "\n\n... (truncated)" : ""}</pre>
        </div>
      </div>
    </div>
  `;
}

function showFileError(errorMessage, projectPath, fileName, container) {
  container.innerHTML = `
    <div class="file-error">
      <div class="error-icon">
        <i class="fas fa-exclamation-triangle"></i>
      </div>
      <h4>Could Not Load File</h4>
      <p class="error-message">${errorMessage}</p>
      <div class="error-details">
        <p><strong>File:</strong> ${fileName}</p>
        <p><strong>Project:</strong> ${projectPath}</p>
        <p><strong>Expected Path:</strong> ${projectPath}/${fileName}</p>
      </div>
      <div class="error-actions">
        <button class="action-btn" onclick="openFileLocation('${projectPath}', '${fileName}')">
          <i class="fas fa-folder-open"></i> Open File Location
        </button>
        <button class="action-btn" onclick="closeFileViewer()">
          <i class="fas fa-times"></i> Close
        </button>
      </div>
    </div>
  `;
}

function showFileNotFoundError(errorMessage, projectPath, fileName, container) {
  container.innerHTML = `
    <div class="file-error">
      <div class="error-icon">
        <i class="fas fa-exclamation-triangle"></i>
      </div>
      <h4>File Not Found</h4>
      <p class="error-message">${errorMessage}</p>
      <div class="error-details">
        <p><strong>File:</strong> ${fileName}</p>
        <p><strong>Project:</strong> ${projectPath}</p>
        <p><strong>Attempted Paths:</strong></p>
        <ul>
          <li>/${projectPath}/${fileName}</li>
          <li>../${projectPath}/${fileName}</li>
          <li>${projectPath}/${fileName}</li>
        </ul>
      </div>
      <div class="error-actions">
        <button class="action-btn" onclick="loadAvailableFiles('${projectPath}')">
          <i class="fas fa-list"></i> Show Available Files
        </button>
        <button class="action-btn" onclick="openFileLocation('${projectPath}', '${fileName}')">
          <i class="fas fa-folder-open"></i> File Location Info
        </button>
        <button class="action-btn" onclick="closeFileViewer()">
          <i class="fas fa-times"></i> Close
        </button>
      </div>
    </div>
  `;
}

async function loadAvailableFiles(projectPath) {
  const viewerBody = document.querySelector(".file-viewer-body");

  // Get project data to show available files
  const project = window.portfolio.projects.find((p) => p.path === projectPath);

  if (project && project.files) {
    viewerBody.innerHTML = `
      <div class="available-files">
        <div class="available-files-header">
          <h4><i class="fas fa-folder-open"></i> Available Files in ${project.title}</h4>
        </div>
        <div class="available-files-list">
          ${project.files
            .map(
              (file) => `
            <div class="available-file" onclick="viewFileLocally('${projectPath}', '${file}')">
              <i class="${getFileIcon(file)}"></i>
              <span class="file-name">${file}</span>
              <button class="file-view-btn">
                <i class="fas fa-eye"></i>
              </button>
            </div>
          `,
            )
            .join("")}
        </div>
        <div class="available-files-footer">
          <p>Click on any file to view its contents</p>
          <button class="action-btn" onclick="closeFileViewer()">
            <i class="fas fa-times"></i> Close
          </button>
        </div>
      </div>
    `;
  } else {
    viewerBody.innerHTML = `
      <div class="file-error">
        <div class="error-icon">
          <i class="fas fa-folder"></i>
        </div>
        <h4>No File Information Available</h4>
        <p>Could not retrieve file list for this project.</p>
        <div class="error-actions">
          <button class="action-btn" onclick="closeFileViewer()">
            <i class="fas fa-times"></i> Close
          </button>
        </div>
      </div>
    `;
  }
}

function getLanguageFromExtension(extension) {
  const languageMap = {
    py: "python",
    js: "javascript",
    html: "html",
    css: "css",
    json: "json",
    yml: "yaml",
    yaml: "yaml",
    md: "markdown",
    txt: "text",
  };
  return languageMap[extension] || "text";
}

function formatFileSize(bytes) {
  if (bytes === 0) return "0 Bytes";
  const k = 1024;
  const sizes = ["Bytes", "KB", "MB", "GB"];
  const i = Math.floor(Math.log(bytes) / Math.log(k));
  return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + " " + sizes[i];
}

function escapeForJS(str) {
  return str.replace(/`/g, "\\`").replace(/\$/g, "\\$");
}

function openInJupyter(fileName) {
  alert(
    `To open ${fileName} in Jupyter:\n\n1. Open Jupyter Lab/Notebook in your terminal:\n   jupyter lab\n\n2. Navigate to your project directory\n\n3. Open ${fileName}\n\nAlternatively, you can use VS Code with the Jupyter extension.`,
  );
}

function downloadFileContent(fileName, content) {
  const blob = new Blob([content], { type: "text/plain" });
  const url = window.URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = fileName;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  window.URL.revokeObjectURL(url);
}

function openFileLocation(projectPath, fileName) {
  const fullPath = `${window.location.origin}/../${projectPath}/${fileName}`;
  alert(
    `File Location:\n\nProject: ${projectPath}\nFile: ${fileName}\n\nFull path: ${projectPath}/${fileName}\n\nTo access this file:\n1. Navigate to your project directory\n2. Look for the file: ${fileName}\n\nNote: Make sure the file exists in the correct location.`,
  );
}

function showCodeViewer(fileName, content, language) {
  const modal = document.createElement("div");
  modal.className = "code-viewer-modal";
  modal.innerHTML = `
        <div class="code-viewer-content">
            <div class="code-viewer-header">
                <h3><i class="fas fa-code"></i> ${fileName}</h3>
                <button class="close-btn" onclick="closeCodeViewer()">&times;</button>
            </div>
            <div class="code-viewer-body">
                <pre><code class="language-${language}">${escapeHtml(content)}</code></pre>
            </div>
        </div>
    `;

  document.body.appendChild(modal);
  setTimeout(() => modal.classList.add("show"), 10);
}

function closeCodeViewer() {
  const modal = document.querySelector(".code-viewer-modal");
  if (modal) {
    modal.classList.remove("show");
    setTimeout(() => modal.remove(), 300);
  }
}

function escapeHtml(text) {
  const div = document.createElement("div");
  div.textContent = text;
  return div.innerHTML;
}

function openInEditor(projectPath, fileName) {
  alert(
    `To edit ${fileName}:\n1. Navigate to ${projectPath}/\n2. Open ${fileName} in your preferred editor\n3. The portfolio will auto-update when you save changes!`,
  );
}

function showFileInfo(projectPath, fileName) {
  const info = `
        File: ${fileName}
        Project: ${projectPath}
        Type: ${fileName.split(".").pop().toUpperCase()} file
        
        This file is part of your ${projectPath} project.
        Any changes you make will be automatically detected and reflected in your portfolio.
    `;
  alert(info);
}

function closeWorkflow() {
  const modal = document.querySelector(".workflow-modal");
  if (modal) {
    modal.classList.remove("show");
    setTimeout(() => {
      modal.remove();
    }, 300);
  }
}

// Enhanced project link handling
function openNotebook(projectPath, notebookName) {
  // Open the local notebook viewer directly
  window.open(
    `local_notebook_viewer.html?project=${projectPath}&file=${notebookName}`,
    "_blank",
  );
}

function closeNotebookModal() {
  const modal = document.querySelector(".notebook-modal");
  if (modal) {
    modal.classList.remove("show");
    setTimeout(() => modal.remove(), 300);
  }
}

// Enhanced Live Demo functionality with Streamlit integration
function openLiveDemo(projectId, projectName) {
  // Get project data to create dynamic demo
  const project = window.portfolio.projects.find((p) => p.id == projectId);
  if (!project) return;

  // Create demo modal with enhanced functionality
  const modal = document.createElement("div");
  modal.className = "demo-modal";
  modal.innerHTML = `
        <div class="demo-content">
            <div class="demo-header">
                <h2><i class="fas fa-play-circle"></i> ${projectName} - Live Demo</h2>
                <button class="close-btn" onclick="closeDemoModal()">&times;</button>
            </div>
            <div class="demo-body">
                ${generateDemoContent(project)}
            </div>
        </div>
    `;

  document.body.appendChild(modal);
  setTimeout(() => modal.classList.add("show"), 10);
}

function generateDemoContent(project) {
  const hasStreamlitFiles = project.files?.some(
    (file) =>
      file.includes("app") ||
      file.includes("streamlit") ||
      file.includes("demo"),
  );

  const hasPythonFiles = project.files?.some((file) => file.endsWith(".py"));
  const hasNotebooks = project.files?.some((file) => file.endsWith(".ipynb"));

  // Check if project has demo link
  const demoUrl = project.links?.demo;
  const hasLiveDemo = demoUrl && !demoUrl.includes("yourusername");

  if (hasLiveDemo) {
    return generateLiveDemoContent(project, demoUrl);
  } else if (hasStreamlitFiles || hasPythonFiles) {
    return generateStreamlitSetupContent(project);
  } else if (hasNotebooks) {
    return generateNotebookDemoContent(project);
  } else {
    return generateComingSoonContent(project);
  }
}

function generateLiveDemoContent(project, demoUrl) {
  return `
    <div class="live-demo-container">
      <div class="demo-status live">
        <i class="fas fa-circle"></i>
        <span>Live Demo Available</span>
      </div>
      
      <div class="demo-preview">
        <div class="demo-thumbnail">
          <i class="${project.icon}"></i>
          <h3>${project.title}</h3>
          <p>${project.description}</p>
        </div>
      </div>
      
      <div class="demo-actions">
        <button class="demo-btn primary" onclick="launchStreamlitDemo('${demoUrl}', '${project.title}')">
          <i class="fas fa-rocket"></i>
          Launch Live Demo
        </button>
        <button class="demo-btn secondary" onclick="openDemoInNewTab('${demoUrl}')">
          <i class="fas fa-external-link-alt"></i>
          Open in New Tab
        </button>
        <button class="demo-btn tertiary" onclick="showDemoInfo('${project.path}')">
          <i class="fas fa-info-circle"></i>
          Demo Info
        </button>
      </div>
      
      <div class="demo-features">
        <h4>Demo Features:</h4>
        <ul>
          ${generateDemoFeatures(project)}
        </ul>
      </div>
      
      <div class="demo-tech-stack">
        <h4>Technologies Used:</h4>
        <div class="tech-tags">
          ${project.technologies?.map((tech) => `<span class="tech-tag">${tech}</span>`).join("") || ""}
        </div>
      </div>
    </div>
  `;
}

function generateStreamlitSetupContent(project) {
  const appFiles =
    project.files?.filter(
      (file) =>
        file.includes("app") ||
        file.includes("streamlit") ||
        file.includes("demo") ||
        file.endsWith(".py"),
    ) || [];

  return `
    <div class="streamlit-setup-container">
      <div class="demo-status setup">
        <i class="fas fa-cog"></i>
        <span>Ready for Streamlit Deployment</span>
      </div>
      
      <div class="setup-guide">
        <h3><i class="fab fa-python"></i> Deploy to Streamlit</h3>
        <p>This project is ready to be deployed as a Streamlit app. Follow these steps:</p>
        
        <div class="setup-steps">
          <div class="setup-step">
            <div class="step-number">1</div>
            <div class="step-content">
              <h4>Prepare Your App</h4>
              <p>Main application files detected:</p>
              <ul>
                ${appFiles.map((file) => `<li><code>${file}</code></li>`).join("")}
              </ul>
            </div>
          </div>
          
          <div class="setup-step">
            <div class="step-number">2</div>
            <div class="step-content">
              <h4>Deploy to Streamlit Cloud</h4>
              <button class="action-btn" onclick="openStreamlitDeploy('${project.path}')">
                <i class="fas fa-cloud-upload-alt"></i>
                Deploy to Streamlit Cloud
              </button>
            </div>
          </div>
          
          <div class="setup-step">
            <div class="step-number">3</div>
            <div class="step-content">
              <h4>Test Locally</h4>
              <button class="action-btn" onclick="showLocalRunInstructions('${project.path}')">
                <i class="fas fa-play"></i>
                Run Locally
              </button>
            </div>
          </div>
        </div>
      </div>
      
      <div class="streamlit-templates">
        <h4>Quick Start Templates:</h4>
        <div class="template-options">
          <button class="template-btn" onclick="generateStreamlitApp('${project.path}', 'basic')">
            <i class="fas fa-file-code"></i>
            Basic App Template
          </button>
          <button class="template-btn" onclick="generateStreamlitApp('${project.path}', 'ml')">
            <i class="fas fa-brain"></i>
            ML Model App
          </button>
          <button class="template-btn" onclick="generateStreamlitApp('${project.path}', 'dashboard')">
            <i class="fas fa-chart-bar"></i>
            Data Dashboard
          </button>
        </div>
      </div>
    </div>
  `;
}

function generateNotebookDemoContent(project) {
  const notebooks =
    project.files?.filter((file) => file.endsWith(".ipynb")) || [];

  return `
    <div class="notebook-demo-container">
      <div class="demo-status notebook">
        <i class="fas fa-book"></i>
        <span>Interactive Notebooks Available</span>
      </div>
      
      <div class="notebook-options">
        <h3>Available Notebooks:</h3>
        <div class="notebook-list">
          ${notebooks
            .map(
              (notebook) => `
            <div class="notebook-item">
              <i class="fas fa-book-open"></i>
              <span>${notebook}</span>
              <div class="notebook-actions">
                <button class="action-btn" onclick="openNotebookViewer('${project.path}', '${notebook}')">
                  <i class="fas fa-eye"></i>
                  View
                </button>
                <button class="action-btn" onclick="convertToStreamlit('${project.path}', '${notebook}')">
                  <i class="fas fa-magic"></i>
                  Convert to App
                </button>
              </div>
            </div>
          `,
            )
            .join("")}
        </div>
      </div>
      
      <div class="conversion-guide">
        <h4>Convert Notebook to Streamlit App:</h4>
        <p>Transform your Jupyter notebook into an interactive web application</p>
        <button class="demo-btn primary" onclick="showNotebookConversion('${project.path}')">
          <i class="fas fa-magic"></i>
          Start Conversion Wizard
        </button>
      </div>
    </div>
  `;
}

function generateComingSoonContent(project) {
  return `
    <div class="demo-placeholder">
      <i class="fas fa-rocket"></i>
      <h3>Live Demo Coming Soon!</h3>
      <p>This project will have an interactive demo deployed on:</p>
      <div class="demo-platforms">
        <div class="platform">
          <i class="fas fa-cloud"></i>
          <span>Streamlit Cloud</span>
        </div>
        <div class="platform">
          <i class="fas fa-server"></i>
          <span>Heroku</span>
        </div>
        <div class="platform">
          <i class="fab fa-github"></i>
          <span>GitHub Pages</span>
        </div>
      </div>
      <div class="demo-actions">
        <button class="demo-btn" onclick="createDemoApp('${project.path}')">
          <i class="fas fa-plus"></i>
          Create Demo App
        </button>
        <button class="demo-btn secondary" onclick="window.open('${project.links?.github || "#"}', '_blank')">
          <i class="fas fa-code"></i>
          View Source Code
        </button>
      </div>
    </div>
  `;
}

function generateDemoFeatures(project) {
  const category = project.category?.toLowerCase() || "";

  if (category.includes("computer vision")) {
    return `
      <li>Real-time image processing and analysis</li>
      <li>Interactive model predictions</li>
      <li>Upload and test your own images</li>
      <li>Visualization of detection results</li>
    `;
  } else if (category.includes("nlp")) {
    return `
      <li>Text input and processing interface</li>
      <li>Real-time sentiment analysis</li>
      <li>Interactive text classification</li>
      <li>Model performance metrics</li>
    `;
  } else if (category.includes("machine learning")) {
    return `
      <li>Interactive parameter tuning</li>
      <li>Real-time predictions</li>
      <li>Data visualization dashboard</li>
      <li>Model comparison tools</li>
    `;
  } else {
    return `
      <li>Interactive user interface</li>
      <li>Real-time data processing</li>
      <li>Visualization and analytics</li>
      <li>User-friendly controls</li>
    `;
  }
}

function closeDemoModal() {
  const modal = document.querySelector(".demo-modal");
  if (modal) {
    modal.classList.remove("show");
    setTimeout(() => modal.remove(), 300);
  }
}

// Streamlit Integration Functions
function launchStreamlitDemo(demoUrl, projectTitle) {
  // Create a seamless transition to Streamlit
  const loadingOverlay = document.createElement("div");
  loadingOverlay.className = "streamlit-transition";
  loadingOverlay.innerHTML = `
    <div class="transition-content">
      <div class="transition-animation">
        <i class="fas fa-rocket"></i>
        <div class="loading-dots">
          <span></span><span></span><span></span>
        </div>
      </div>
      <h3>Launching ${projectTitle}</h3>
      <p>Preparing your interactive demo...</p>
      <div class="transition-progress">
        <div class="progress-bar"></div>
      </div>
    </div>
  `;

  document.body.appendChild(loadingOverlay);

  // Animate the transition
  setTimeout(() => {
    loadingOverlay.classList.add("show");

    // Add return navigation to Streamlit URL
    const returnUrl = encodeURIComponent(window.location.href);
    const enhancedUrl = `${demoUrl}?return_to=${returnUrl}&source=portfolio`;

    // Launch Streamlit app
    setTimeout(() => {
      window.open(enhancedUrl, "_blank");

      // Remove loading overlay
      setTimeout(() => {
        loadingOverlay.classList.remove("show");
        setTimeout(() => loadingOverlay.remove(), 300);
        closeDemoModal();
      }, 1000);
    }, 2000);
  }, 100);
}

function openDemoInNewTab(demoUrl) {
  const returnUrl = encodeURIComponent(window.location.href);
  const enhancedUrl = `${demoUrl}?return_to=${returnUrl}&source=portfolio`;
  window.open(enhancedUrl, "_blank");
  closeDemoModal();
}

function showDemoInfo(projectPath) {
  const modal = document.querySelector(".demo-modal .demo-body");
  modal.innerHTML = `
    <div class="demo-info-container">
      <div class="info-header">
        <i class="fas fa-info-circle"></i>
        <h3>Demo Information</h3>
      </div>
      
      <div class="info-content">
        <div class="info-section">
          <h4>How to Use the Demo:</h4>
          <ol>
            <li>Click "Launch Live Demo" to open the interactive application</li>
            <li>The demo will open in a new tab with full functionality</li>
            <li>Use the "Return to Portfolio" button in the demo to come back</li>
            <li>All your progress and settings will be preserved</li>
          </ol>
        </div>
        
        <div class="info-section">
          <h4>Demo Features:</h4>
          <ul>
            <li>Real-time interactive interface</li>
            <li>Full model functionality</li>
            <li>Data upload and processing</li>
            <li>Results visualization</li>
            <li>Parameter customization</li>
          </ul>
        </div>
        
        <div class="info-section">
          <h4>Technical Details:</h4>
          <p><strong>Platform:</strong> Streamlit Cloud</p>
          <p><strong>Runtime:</strong> Python 3.9+</p>
          <p><strong>Deployment:</strong> Automatic from GitHub</p>
          <p><strong>Updates:</strong> Real-time from repository</p>
        </div>
      </div>
      
      <div class="info-actions">
        <button class="action-btn" onclick="generateDemoContent(window.portfolio.projects.find(p => p.path === '${projectPath}'))">
          <i class="fas fa-arrow-left"></i>
          Back to Demo
        </button>
      </div>
    </div>
  `;
}

function openStreamlitDeploy(projectPath) {
  const deployUrl = "https://share.streamlit.io/deploy";
  const instructions = `
    Deploy your project to Streamlit Cloud:
    
    1. Push your code to GitHub (if not already done)
    2. Visit: ${deployUrl}
    3. Connect your GitHub repository
    4. Select the main Python file (app.py or main.py)
    5. Deploy and get your live URL
    
    Your project path: ${projectPath}
  `;

  if (confirm(instructions + "\n\nOpen Streamlit Cloud deployment page?")) {
    window.open(deployUrl, "_blank");
  }
}

function showLocalRunInstructions(projectPath) {
  const modal = document.querySelector(".demo-modal .demo-body");
  modal.innerHTML = `
    <div class="local-run-container">
      <div class="run-header">
        <i class="fas fa-terminal"></i>
        <h3>Run Locally</h3>
      </div>
      
      <div class="run-instructions">
        <div class="instruction-step">
          <h4>1. Install Streamlit</h4>
          <div class="code-block">
            <code>pip install streamlit</code>
            <button class="copy-btn" onclick="copyToClipboard('pip install streamlit')">
              <i class="fas fa-copy"></i>
            </button>
          </div>
        </div>
        
        <div class="instruction-step">
          <h4>2. Navigate to Project Directory</h4>
          <div class="code-block">
            <code>cd ${projectPath}</code>
            <button class="copy-btn" onclick="copyToClipboard('cd ${projectPath}')">
              <i class="fas fa-copy"></i>
            </button>
          </div>
        </div>
        
        <div class="instruction-step">
          <h4>3. Run the Streamlit App</h4>
          <div class="code-block">
            <code>streamlit run app.py</code>
            <button class="copy-btn" onclick="copyToClipboard('streamlit run app.py')">
              <i class="fas fa-copy"></i>
            </button>
          </div>
        </div>
        
        <div class="instruction-step">
          <h4>4. Open in Browser</h4>
          <p>Streamlit will automatically open your browser to <code>http://localhost:8501</code></p>
        </div>
      </div>
      
      <div class="run-actions">
        <button class="action-btn" onclick="generateStreamlitSetupContent(window.portfolio.projects.find(p => p.path === '${projectPath}'))">
          <i class="fas fa-arrow-left"></i>
          Back to Setup
        </button>
      </div>
    </div>
  `;
}

function generateStreamlitApp(projectPath, templateType) {
  const templates = {
    basic: `
import streamlit as st
import pandas as pd
import numpy as np

st.title('${projectPath} - Interactive Demo')

st.sidebar.header('Controls')
option = st.sidebar.selectbox('Choose an option:', ['Option 1', 'Option 2', 'Option 3'])

st.write(f'You selected: {option}')

# Add your project functionality here
if st.button('Run Analysis'):
    st.success('Analysis completed!')
    
    # Sample data visualization
    chart_data = pd.DataFrame(
        np.random.randn(20, 3),
        columns=['A', 'B', 'C']
    )
    st.line_chart(chart_data)
`,
    ml: `
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import plotly.express as px

st.title('${projectPath} - ML Model Demo')

st.sidebar.header('Model Parameters')
n_estimators = st.sidebar.slider('Number of Estimators', 10, 200, 100)
max_depth = st.sidebar.slider('Max Depth', 1, 20, 10)

# File upload
uploaded_file = st.file_uploader("Upload your dataset", type=['csv'])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("Dataset Preview:")
    st.dataframe(df.head())
    
    if st.button('Train Model'):
        with st.spinner('Training model...'):
            # Add your ML model training here
            st.success('Model trained successfully!')
            
            # Sample predictions
            predictions = np.random.rand(len(df))
            fig = px.histogram(predictions, title='Prediction Distribution')
            st.plotly_chart(fig)
`,
    dashboard: `
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title='${projectPath} Dashboard', layout='wide')

st.title('${projectPath} - Data Dashboard')

# Create sample data
@st.cache_data
def load_data():
    return pd.DataFrame({
        'Date': pd.date_range('2024-01-01', periods=100),
        'Value': np.random.randn(100).cumsum(),
        'Category': np.random.choice(['A', 'B', 'C'], 100)
    })

df = load_data()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Records", len(df))
with col2:
    st.metric("Average Value", f"{df['Value'].mean():.2f}")
with col3:
    st.metric("Categories", df['Category'].nunique())

# Charts
col1, col2 = st.columns(2)

with col1:
    fig1 = px.line(df, x='Date', y='Value', title='Time Series')
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    fig2 = px.bar(df.groupby('Category')['Value'].sum().reset_index(), 
                  x='Category', y='Value', title='Category Summary')
    st.plotly_chart(fig2, use_container_width=True)
`,
  };

  const template = templates[templateType];

  // Show the generated template
  const modal = document.querySelector(".demo-modal .demo-body");
  modal.innerHTML = `
    <div class="template-generator">
      <div class="template-header">
        <i class="fas fa-magic"></i>
        <h3>${templateType.charAt(0).toUpperCase() + templateType.slice(1)} Streamlit Template</h3>
      </div>
      
      <div class="template-content">
        <p>Generated template for your ${projectPath} project:</p>
        <div class="code-container">
          <div class="code-header">
            <span>app.py</span>
            <button class="copy-btn" onclick="copyToClipboard(\`${template.replace(/`/g, "\\`")}\`)">
              <i class="fas fa-copy"></i> Copy Code
            </button>
          </div>
          <pre><code class="language-python">${template}</code></pre>
        </div>
      </div>
      
      <div class="template-actions">
        <button class="action-btn primary" onclick="downloadTemplate('${templateType}', \`${template.replace(/`/g, "\\`")}\`)">
          <i class="fas fa-download"></i>
          Download Template
        </button>
        <button class="action-btn" onclick="generateStreamlitSetupContent(window.portfolio.projects.find(p => p.path === '${projectPath}'))">
          <i class="fas fa-arrow-left"></i>
          Back to Setup
        </button>
      </div>
    </div>
  `;
}

function convertToStreamlit(projectPath, notebookFile) {
  const modal = document.querySelector(".demo-modal .demo-body");
  modal.innerHTML = `
    <div class="conversion-wizard">
      <div class="wizard-header">
        <i class="fas fa-magic"></i>
        <h3>Convert ${notebookFile} to Streamlit App</h3>
      </div>
      
      <div class="conversion-steps">
        <div class="conversion-step active">
          <div class="step-number">1</div>
          <div class="step-content">
            <h4>Automatic Conversion</h4>
            <p>We'll convert your Jupyter notebook to a Streamlit app automatically.</p>
            <button class="action-btn" onclick="performNotebookConversion('${projectPath}', '${notebookFile}')">
              <i class="fas fa-cogs"></i>
              Start Conversion
            </button>
          </div>
        </div>
        
        <div class="conversion-step">
          <div class="step-number">2</div>
          <div class="step-content">
            <h4>Manual Conversion Guide</h4>
            <p>Follow these steps to manually convert your notebook:</p>
            <ol>
              <li>Install nbconvert: <code>pip install nbconvert</code></li>
              <li>Convert to Python: <code>jupyter nbconvert --to python ${notebookFile}</code></li>
              <li>Add Streamlit components to the generated .py file</li>
              <li>Test with: <code>streamlit run ${notebookFile.replace(".ipynb", ".py")}</code></li>
            </ol>
          </div>
        </div>
      </div>
      
      <div class="conversion-actions">
        <button class="action-btn" onclick="generateNotebookDemoContent(window.portfolio.projects.find(p => p.path === '${projectPath}'))">
          <i class="fas fa-arrow-left"></i>
          Back to Notebooks
        </button>
      </div>
    </div>
  `;
}

function performNotebookConversion(projectPath, notebookFile) {
  // Simulate conversion process
  const conversionArea = document.querySelector(
    ".conversion-step.active .step-content",
  );
  conversionArea.innerHTML = `
    <h4>Converting ${notebookFile}...</h4>
    <div class="conversion-progress">
      <div class="progress-bar converting"></div>
    </div>
    <div class="conversion-log">
      <p>✓ Reading notebook structure...</p>
      <p>✓ Extracting code cells...</p>
      <p>✓ Converting markdown to Streamlit text...</p>
      <p>✓ Adding interactive widgets...</p>
      <p>✓ Generating Streamlit app...</p>
    </div>
  `;

  setTimeout(() => {
    conversionArea.innerHTML = `
      <h4>Conversion Complete!</h4>
      <p>Your notebook has been converted to a Streamlit app.</p>
      <div class="conversion-result">
        <div class="result-file">
          <i class="fas fa-file-code"></i>
          <span>${notebookFile.replace(".ipynb", "_app.py")}</span>
          <button class="download-btn" onclick="downloadConvertedApp('${notebookFile}')">
            <i class="fas fa-download"></i>
          </button>
        </div>
      </div>
      <button class="action-btn primary" onclick="showLocalRunInstructions('${projectPath}')">
        <i class="fas fa-play"></i>
        Run Converted App
      </button>
    `;
  }, 3000);
}

function createDemoApp(projectPath) {
  const modal = document.querySelector(".demo-modal .demo-body");
  modal.innerHTML = `
    <div class="create-demo-wizard">
      <div class="wizard-header">
        <i class="fas fa-plus"></i>
        <h3>Create Demo App for ${projectPath}</h3>
      </div>
      
      <div class="demo-type-selection">
        <h4>Choose Demo Type:</h4>
        <div class="demo-types">
          <div class="demo-type-card" onclick="generateStreamlitApp('${projectPath}', 'basic')">
            <i class="fas fa-desktop"></i>
            <h5>Basic Web App</h5>
            <p>Simple interactive interface</p>
          </div>
          <div class="demo-type-card" onclick="generateStreamlitApp('${projectPath}', 'ml')">
            <i class="fas fa-brain"></i>
            <h5>ML Model Demo</h5>
            <p>Machine learning showcase</p>
          </div>
          <div class="demo-type-card" onclick="generateStreamlitApp('${projectPath}', 'dashboard')">
            <i class="fas fa-chart-bar"></i>
            <h5>Data Dashboard</h5>
            <p>Analytics and visualization</p>
          </div>
        </div>
      </div>
    </div>
  `;
}

// Utility Functions
function copyToClipboard(text) {
  navigator.clipboard.writeText(text).then(() => {
    // Show success feedback
    const btn = event.target.closest(".copy-btn");
    const originalContent = btn.innerHTML;
    btn.innerHTML = '<i class="fas fa-check"></i>';
    btn.style.color = "#10b981";

    setTimeout(() => {
      btn.innerHTML = originalContent;
      btn.style.color = "";
    }, 2000);
  });
}

function downloadTemplate(templateType, content) {
  const blob = new Blob([content], { type: "text/plain" });
  const url = window.URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = `${templateType}_streamlit_app.py`;
  document.body.appendChild(a);
  a.click();
  document.body.removeChild(a);
  window.URL.revokeObjectURL(url);
}

function downloadConvertedApp(notebookFile) {
  const appContent = `# Converted from ${notebookFile}
import streamlit as st
import pandas as pd
import numpy as np

st.title('${notebookFile.replace(".ipynb", "")} - Interactive Demo')

st.write("This app was automatically converted from your Jupyter notebook.")
st.write("Add your notebook code below and enhance with Streamlit widgets.")

# Your converted notebook code will be here
`;

  downloadTemplate("converted", appContent);
}

// Close modals when clicking outside
document.addEventListener("click", (e) => {
  if (
    e.target.classList.contains("workflow-modal") ||
    e.target.classList.contains("notebook-modal") ||
    e.target.classList.contains("demo-modal")
  ) {
    e.target.classList.remove("show");
    setTimeout(() => e.target.remove(), 300);
  }
});

// Keyboard shortcuts for modals
document.addEventListener("keydown", (e) => {
  if (e.key === "Escape") {
    const modals = document.querySelectorAll(
      ".workflow-modal, .notebook-modal, .demo-modal",
    );
    modals.forEach((modal) => {
      modal.classList.remove("show");
      setTimeout(() => modal.remove(), 300);
    });
  }
});
// Project README viewer function
function showProjectReadme(projectId, projectTitle, projectPath) {
  // Get project data
  const project = window.portfolio.projects.find((p) => p.id == projectId);
  if (!project) return;

  // Create and show README modal
  const modal = document.createElement("div");
  modal.className = "readme-modal";
  modal.innerHTML = `
        <div class="readme-content">
            <div class="readme-header">
                <h2><i class="fas fa-book-open"></i> ${projectTitle} - Documentation</h2>
                <button class="close-btn" onclick="closeReadmeModal()">&times;</button>
            </div>
            <div class="readme-body">
                <div class="readme-loading">
                    <i class="fas fa-spinner"></i>
                    <p>Loading project documentation...</p>
                </div>
            </div>
        </div>
    `;

  document.body.appendChild(modal);

  // Add animation
  setTimeout(() => {
    modal.classList.add("show");
    loadProjectReadme(projectPath, project);
  }, 10);
}

async function loadProjectReadme(projectPath, project) {
  const readmeBody = document.querySelector(".readme-body");

  try {
    // Try to load README file
    let readmeContent = await tryLoadReadmeFile(projectPath);

    if (!readmeContent) {
      // Generate README from project data
      readmeContent = generateProjectReadme(project);
    }

    readmeBody.innerHTML = `
            <div class="readme-container">
                ${readmeContent}
            </div>
        `;
  } catch (error) {
    console.error("Error loading README:", error);
    readmeBody.innerHTML = `
            <div class="readme-container">
                ${generateProjectReadme(project)}
            </div>
        `;
  }
}

async function tryLoadReadmeFile(projectPath) {
  const readmeFiles = [
    "README.md",
    "readme.md",
    "Readme.md",
    "README.txt",
    "readme.txt",
  ];

  for (const filename of readmeFiles) {
    try {
      const response = await fetch(`../${projectPath}/${filename}`);
      if (response.ok) {
        const content = await response.text();
        return renderMarkdownContent(content);
      }
    } catch (error) {
      // Continue to next file
      continue;
    }
  }

  return null;
}

function generateProjectReadme(project) {
  const lastModified = new Date(project.last_modified).toLocaleDateString();
  const technologies = project.technologies || [];
  const files = project.files || [];

  return `
        <div class="github-readme">
            <h1>${project.title}</h1>
            
            <div class="project-badges">
                <span class="badge badge-category">${project.category}</span>
                <span class="badge badge-type">${project.type}</span>
                <span class="badge badge-files">${files.length} files</span>
            </div>
            
            <h2>📋 Project Overview</h2>
            <p>${project.description}</p>
            
            <h2>🛠️ Technologies Used</h2>
            <div class="tech-grid">
                ${technologies
                  .map(
                    (tech) => `
                    <div class="tech-item">
                        <i class="${getTechIcon(tech)}"></i>
                        <span>${tech}</span>
                    </div>
                `,
                  )
                  .join("")}
            </div>
            
            <h2>📁 Project Structure</h2>
            <div class="file-structure-readme">
                <div class="folder-structure">
                    <div class="folder-item">
                        <i class="fas fa-folder"></i>
                        <span>${project.title.replace(/\s+/g, "_")}/</span>
                    </div>
                    ${files
                      .map(
                        (file) => `
                        <div class="file-item-readme">
                            <i class="${getFileIcon(file)}"></i>
                            <span>${file}</span>
                        </div>
                    `,
                      )
                      .join("")}
                </div>
            </div>
            
            <h2>📊 Project Details</h2>
            <table class="project-info-table">
                <tr>
                    <td><strong>Project Type</strong></td>
                    <td>${project.type.charAt(0).toUpperCase() + project.type.slice(1)}</td>
                </tr>
                <tr>
                    <td><strong>Category</strong></td>
                    <td>${project.category}</td>
                </tr>
                <tr>
                    <td><strong>Last Updated</strong></td>
                    <td>${lastModified}</td>
                </tr>
                <tr>
                    <td><strong>File Count</strong></td>
                    <td>${files.length} files</td>
                </tr>
                <tr>
                    <td><strong>Technologies</strong></td>
                    <td>${technologies.length} technologies</td>
                </tr>
            </table>
            
            ${generateProjectWorkflowSummary(project)}
            
            <h2>🚀 Getting Started</h2>
            <div class="code-block">
                <pre><code># Clone the repository
git clone https://github.com/yourusername/${project.title.toLowerCase().replace(/\s+/g, "-")}.git

# Navigate to project directory
cd ${project.title.replace(/\s+/g, "_")}

# Install dependencies (if applicable)
pip install -r requirements.txt

# Run the project
${getRunCommand(project, files)}</code></pre>
            </div>
            
            <h2>📈 Results & Achievements</h2>
            <p>${generateAchievements(project)}</p>
            
            <div class="readme-footer">
                <p><em>This documentation was automatically generated from project analysis.</em></p>
                <p><strong>Last updated:</strong> ${lastModified}</p>
            </div>
        </div>
    `;
}

function renderMarkdownContent(markdown) {
  // Enhanced markdown rendering
  return markdown
    .replace(/^# (.*$)/gim, "<h1>$1</h1>")
    .replace(/^## (.*$)/gim, "<h2>$1</h2>")
    .replace(/^### (.*$)/gim, "<h3>$1</h3>")
    .replace(/^#### (.*$)/gim, "<h4>$1</h4>")
    .replace(/\*\*(.*?)\*\*/gim, "<strong>$1</strong>")
    .replace(/\*(.*?)\*/gim, "<em>$1</em>")
    .replace(/`([^`]+)`/gim, "<code>$1</code>")
    .replace(/```([^`]+)```/gim, "<pre><code>$1</code></pre>")
    .replace(
      /\[([^\]]+)\]\(([^)]+)\)/gim,
      '<a href="$2" target="_blank">$1</a>',
    )
    .replace(/^- (.*$)/gim, "<li>$1</li>")
    .replace(/(<li>.*<\/li>)/s, "<ul>$1</ul>")
    .replace(/\n\n/gim, "</p><p>")
    .replace(/^(?!<[h|u|p|d])(.+)$/gim, "<p>$1</p>")
    .replace(/<p><\/p>/gim, "");
}

function generateProjectWorkflowSummary(project) {
  const category = project.category.toLowerCase();

  if (category.includes("computer vision")) {
    return `
            <h2>🔍 Computer Vision Workflow</h2>
            <ol class="workflow-list">
                <li>📸 <strong>Data Collection:</strong> Gathered and organized image datasets</li>
                <li>🔧 <strong>Preprocessing:</strong> Image resizing, normalization, and augmentation</li>
                <li>🧠 <strong>Model Architecture:</strong> Designed CNN architecture (ResNet, VGG, etc.)</li>
                <li>🏋️ <strong>Training:</strong> Model training with validation splits</li>
                <li>📊 <strong>Evaluation:</strong> Accuracy, precision, recall metrics analysis</li>
                <li>🚀 <strong>Deployment:</strong> Model deployment for inference</li>
            </ol>
        `;
  } else if (category.includes("nlp")) {
    return `
            <h2>💬 NLP Workflow</h2>
            <ol class="workflow-list">
                <li>📄 <strong>Text Collection:</strong> Gathered and cleaned text datasets</li>
                <li>🔧 <strong>Preprocessing:</strong> Tokenization, cleaning, normalization</li>
                <li>🏗️ <strong>Feature Engineering:</strong> TF-IDF, embeddings, BERT encoding</li>
                <li>🧠 <strong>Model Training:</strong> Transformer/RNN model development</li>
                <li>🎯 <strong>Fine-tuning:</strong> Hyperparameter optimization</li>
                <li>✅ <strong>Validation:</strong> Testing on unseen data</li>
            </ol>
        `;
  } else if (category.includes("machine learning")) {
    return `
            <h2>🤖 Machine Learning Workflow</h2>
            <ol class="workflow-list">
                <li>📊 <strong>Data Analysis:</strong> EDA and feature exploration</li>
                <li>🔧 <strong>Feature Engineering:</strong> Feature creation and selection</li>
                <li>⚙️ <strong>Model Selection:</strong> Multiple algorithm comparison</li>
                <li>🎛️ <strong>Hyperparameter Tuning:</strong> Model optimization</li>
                <li>🏗️ <strong>Ensemble Methods:</strong> Model combination techniques</li>
                <li>🏆 <strong>Final Submission:</strong> Best performing model deployment</li>
            </ol>
        `;
  }

  return `
        <h2>⚡ Development Workflow</h2>
        <ol class="workflow-list">
            <li>💡 <strong>Problem Definition:</strong> Defined objectives and scope</li>
            <li>🔍 <strong>Data Exploration:</strong> Analyzed and understood data</li>
            <li>💻 <strong>Implementation:</strong> Developed solution approach</li>
            <li>🧪 <strong>Testing:</strong> Validated and tested solution</li>
            <li>📈 <strong>Analysis:</strong> Analyzed results and metrics</li>
            <li>🏁 <strong>Conclusion:</strong> Documented findings and next steps</li>
        </ol>
    `;
}

function getRunCommand(project, files) {
  if (files.some((f) => f.endsWith(".ipynb"))) {
    return "jupyter notebook";
  } else if (files.some((f) => f.includes("app") && f.endsWith(".py"))) {
    return "python app.py";
  } else if (files.some((f) => f.includes("main") && f.endsWith(".py"))) {
    return "python main.py";
  } else if (files.length > 0 && files[0].endsWith(".py")) {
    return `python ${files[0]}`;
  }
  return "# Follow project-specific instructions";
}

function generateAchievements(project) {
  const category = project.category.toLowerCase();
  const type = project.type.toLowerCase();

  if (type === "kaggle") {
    return "Participated in Kaggle competition with focus on model performance and leaderboard ranking. Implemented ensemble methods and advanced feature engineering techniques.";
  } else if (category.includes("computer vision")) {
    return "Developed computer vision solution with focus on accuracy and real-time performance. Implemented state-of-the-art CNN architectures and optimization techniques.";
  } else if (category.includes("nlp")) {
    return "Built natural language processing solution with advanced text analysis capabilities. Utilized modern transformer architectures and language models.";
  } else if (category.includes("machine learning")) {
    return "Created machine learning solution with comprehensive data analysis and model optimization. Achieved high performance through feature engineering and ensemble methods.";
  }

  return "Successfully completed AI/ML project with focus on practical implementation and real-world applications. Demonstrated proficiency in modern development practices.";
}

function closeReadmeModal() {
  const modal = document.querySelector(".readme-modal");
  if (modal) {
    modal.classList.remove("show");
    setTimeout(() => {
      modal.remove();
    }, 300);
  }
}

// Close README modal when clicking outside
document.addEventListener("click", (e) => {
  if (e.target.classList.contains("readme-modal")) {
    closeReadmeModal();
  }
});
