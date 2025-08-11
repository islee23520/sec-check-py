import requests
import time
import csv
import os

def load_vulnerability_paths(csv_file="vulnerability_paths.csv"):
    """Load vulnerability paths from CSV file."""
    paths = []
    categories = {}
    
    if not os.path.exists(csv_file):
        print(f"❌ CSV file '{csv_file}' not found. Using default paths.")
        return get_default_paths()
    
    try:
        with open(csv_file, 'r', encoding='utf-8') as file:
            csv_reader = csv.reader(file)
            
            for row in csv_reader:
                # Skip comments and empty lines
                if not row or row[0].startswith('#'):
                    continue
                
                # Expected format: category,path,description,risk_level,enabled
                if len(row) >= 5:
                    category, path, description, risk_level, enabled = row[:5]
                    
                    # Only include enabled paths
                    if enabled.strip() == '1':
                        paths.append({
                            'category': category.strip(),
                            'path': path.strip(),
                            'description': description.strip(),
                            'risk_level': risk_level.strip()
                        })
                        
                        # Group by category
                        if category not in categories:
                            categories[category] = []
                        categories[category].append(path.strip())
        
        print(f"✅ Loaded {len(paths)} vulnerability paths from '{csv_file}'")
        print(f"📁 Categories: {len(categories)}")
        
        return paths, categories
        
    except Exception as e:
        print(f"❌ Error loading CSV file: {e}")
        print("Using default paths instead.")
        return get_default_paths()

def get_default_paths():
    """Fallback default paths if CSV file is not available."""
    default_paths = [
        ".git/config", ".env", "web.config", "robots.txt", "sitemap.xml",
        ".htaccess", "wp-config.php", "config.php", "admin/", "api/",
        "phpinfo.php", "debug.php", "logs/", "backup/", "temp/"
    ]
    
    paths = []
    for path in default_paths:
        paths.append({
            'category': 'default',
            'path': path,
            'description': f'Default path: {path}',
            'risk_level': 'MEDIUM'
        })
    
    categories = {'default': default_paths}
    return paths, categories

def get_target_url():
    """Gets the target URL from user input."""
    print("🔍 Web Security Vulnerability Scanner")
    print("=" * 50)
    
    while True:
        url = input("Enter target URL (e.g., https://example.com/): ").strip()
        
        if not url:
            print("❌ Please enter a URL.")
            continue
            
        # URL format validation
        if not url.startswith(('http://', 'https://')):
            print("❌ URL must start with http:// or https://")
            continue
            
        # Add slash at the end if not present
        if not url.endswith('/'):
            url += '/'
            
        # Confirmation
        confirm = input(f"Is the target URL '{url}' correct? (y/n): ").strip().lower()
        if confirm in ['y', 'yes', 'ㅇ', '예']:
            return url
        else:
            print("Please enter again.")

def check_vulnerability(base_url, path_info):
    """Check a single vulnerability path."""
    path = path_info['path']
    category = path_info['category']
    description = path_info['description']
    risk_level = path_info['risk_level']
    
    try:
        full_url = base_url + path
        response = requests.get(full_url, timeout=10)
        
        if response.status_code == 200:
            content_preview = response.text[:200] if response.text else "Empty response"
            print(f"[Vulnerability Found] {full_url}")
            print(f"   Category: {category}")
            print(f"   Risk Level: {risk_level}")
            print(f"   Description: {description}")
            print(f"   Response code: {response.status_code}")
            print(f"   Content preview: {content_preview}...")
            print(f"   Response size: {len(response.content)} bytes")
            return True
        elif response.status_code == 403:
            print(f"[Access Denied] {full_url} - Response code: {response.status_code}")
            return False
        elif response.status_code == 404:
            print(f"[Safe] {full_url} - Response code: {response.status_code}")
            return False
        else:
            print(f"[Warning] {full_url} - Response code: {response.status_code}")
            return False
            
    except requests.exceptions.Timeout:
        print(f"[Timeout] {full_url} - Request timeout")
        return False
    except requests.exceptions.RequestException as e:
        print(f"[Error] {full_url} - Connection failed: {e}")
        return False

def show_scan_options(categories):
    """Show available scan options and let user choose."""
    print("\n📋 Available scan categories:")
    print("-" * 50)
    
    category_list = list(categories.keys())
    for i, category in enumerate(category_list, 1):
        path_count = len(categories[category])
        print(f"{i:2d}. {category} ({path_count} paths)")
    
    print(f"{len(category_list) + 1:2d}. All categories")
    print(f"{len(category_list) + 2:2d}. Custom selection")
    
    while True:
        try:
            choice = input(f"\nSelect scan option (1-{len(category_list) + 2}): ").strip()
            choice_num = int(choice)
            
            if choice_num == len(category_list) + 1:
                return "all"
            elif choice_num == len(category_list) + 2:
                return "custom"
            elif 1 <= choice_num <= len(category_list):
                return category_list[choice_num - 1]
            else:
                print("❌ Invalid choice. Please try again.")
        except ValueError:
            print("❌ Please enter a valid number.")

def get_custom_categories(categories):
    """Get custom category selection from user."""
    print("\n📋 Select categories to scan (comma-separated numbers):")
    print("-" * 50)
    
    category_list = list(categories.keys())
    for i, category in enumerate(category_list, 1):
        path_count = len(categories[category])
        print(f"{i:2d}. {category} ({path_count} paths)")
    
    while True:
        try:
            selection = input("Enter category numbers (e.g., 1,3,5): ").strip()
            selected_indices = [int(x.strip()) - 1 for x in selection.split(',')]
            
            selected_categories = []
            for idx in selected_indices:
                if 0 <= idx < len(category_list):
                    selected_categories.append(category_list[idx])
                else:
                    print(f"❌ Invalid category number: {idx + 1}")
                    continue
            
            if selected_categories:
                return selected_categories
            else:
                print("❌ No valid categories selected.")
        except ValueError:
            print("❌ Please enter valid numbers separated by commas.")

def main():
    # Load vulnerability paths from CSV
    vulnerability_paths, categories = load_vulnerability_paths()
    
    if not vulnerability_paths:
        print("❌ No vulnerability paths loaded. Exiting.")
        return
    
    # Get target URL from user
    url = get_target_url()
    
    # Show scan options
    scan_option = show_scan_options(categories)
    
    # Filter paths based on user selection
    if scan_option == "all":
        paths_to_scan = vulnerability_paths
    elif scan_option == "custom":
        selected_categories = get_custom_categories(categories)
        paths_to_scan = [path for path in vulnerability_paths if path['category'] in selected_categories]
    else:
        paths_to_scan = [path for path in vulnerability_paths if path['category'] == scan_option]
    
    print(f"\n🔍 Starting web security vulnerability scan...")
    print(f"Target URL: {url}")
    print(f"Selected option: {scan_option}")
    print(f"Number of paths to scan: {len(paths_to_scan)}")
    print("-" * 50)
    
    vulnerable_count = 0
    start_time = time.time()
    
    for i, path_info in enumerate(paths_to_scan, 1):
        print(f"[{i}/{len(paths_to_scan)}] Scanning: {path_info['path']} ({path_info['category']})")
        if check_vulnerability(url, path_info):
            vulnerable_count += 1
        time.sleep(0.5)  # Delay to prevent server overload
    
    end_time = time.time()
    duration = end_time - start_time
    
    print("-" * 50)
    print(f"📊 Scan completed!")
    print(f"Total scan time: {duration:.2f} seconds")
    print(f"Vulnerabilities found: {vulnerable_count}")
    print(f"Paths scanned: {len(paths_to_scan)}")
    
    if vulnerable_count > 0:
        print("⚠️  Vulnerabilities found. Immediate action required!")
    else:
        print("✅ No vulnerabilities found.")

if __name__ == "__main__":
    main()