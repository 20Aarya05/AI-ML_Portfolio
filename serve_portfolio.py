#!/usr/bin/env python3
"""
Simple HTTP server for the AI Portfolio
Serves the portfolio with auto-refresh capabilities
"""

import http.server
import socketserver
import webbrowser
import threading
import time
import os
from pathlib import Path

class PortfolioHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(Path(__file__).parent), **kwargs)
    
    def end_headers(self):
        # Add CORS headers for local development
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        super().end_headers()
    
    def do_GET(self):
        # Handle requests for project files
        if self.path.startswith('/../'):
            # Remove the leading slash and handle relative paths
            file_path = self.path[1:]  # Remove leading slash
            # Navigate up from portfolio directory to project root
            portfolio_dir = Path(__file__).parent
            project_root = portfolio_dir.parent
            full_path = project_root / file_path[3:]  # Remove '../' prefix
            
            print(f"Attempting to serve file: {full_path}")
            
            if full_path.exists() and full_path.is_file():
                try:
                    # Check file size to avoid loading huge files
                    file_size = full_path.stat().st_size
                    if file_size > 10 * 1024 * 1024:  # 10MB limit
                        self.send_error(413, "File too large")
                        return
                    
                    with open(full_path, 'rb') as f:
                        content = f.read()
                    
                    # Determine content type
                    content_type = self.guess_type(str(full_path))
                    
                    self.send_response(200)
                    self.send_header('Content-Type', content_type)
                    self.send_header('Content-Length', str(len(content)))
                    self.end_headers()
                    self.wfile.write(content)
                    return
                except Exception as e:
                    print(f"Error serving file {full_path}: {e}")
                    self.send_error(500, f"Error reading file: {str(e)}")
                    return
            else:
                print(f"File not found: {full_path}")
                self.send_error(404, f"File not found: {file_path}")
                return
        
        # Default handling for other requests
        super().do_GET()

def run_scanner_in_background():
    """Run the portfolio scanner in the background"""
    from portfolio_scanner import PortfolioScanner
    
    scanner = PortfolioScanner()
    
    while True:
        try:
            scanner.scan_projects()
            print("📊 Portfolio data updated")
            time.sleep(30)  # Update every 30 seconds
        except Exception as e:
            print(f"Error updating portfolio: {e}")
            time.sleep(60)  # Wait longer on error

def main():
    PORT = 8002  # Changed to avoid port conflict
    
    print("🚀 Starting AI Portfolio Server...")
    print(f"📁 Serving from: {Path(__file__).parent}")
    
    # Start background scanner
    scanner_thread = threading.Thread(target=run_scanner_in_background, daemon=True)
    scanner_thread.start()
    print("🔍 Background scanner started")
    
    # Start HTTP server
    with socketserver.TCPServer(("", PORT), PortfolioHandler) as httpd:
        url = f"http://localhost:{PORT}"
        print(f"🌐 Server running at: {url}")
        print("📱 Opening portfolio in browser...")
        
        # Open browser after a short delay
        threading.Timer(1.0, lambda: webbrowser.open(url)).start()
        
        print("\n✨ Your AI Portfolio is now live!")
        print("🔄 Auto-updating every 30 seconds")
        print("⏹️  Press Ctrl+C to stop the server")
        print("-" * 50)
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n👋 Shutting down server...")
            httpd.shutdown()

if __name__ == "__main__":
    main()