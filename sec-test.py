import requests
import time

def get_target_url():
    """사용자로부터 대상 URL을 입력받습니다."""
    print("🔍 웹 보안 취약점 점검 도구")
    print("=" * 50)
    
    while True:
        url = input("대상 URL을 입력하세요 (예: https://example.com/): ").strip()
        
        if not url:
            print("❌ URL을 입력해주세요.")
            continue
            
        # URL 형식 검증
        if not url.startswith(('http://', 'https://')):
            print("❌ URL은 http:// 또는 https://로 시작해야 합니다.")
            continue
            
        # URL 끝에 슬래시가 없으면 추가
        if not url.endswith('/'):
            url += '/'
            
        # 확인
        confirm = input(f"대상 URL이 '{url}' 맞나요? (y/n): ").strip().lower()
        if confirm in ['y', 'yes', 'ㅇ', '예']:
            return url
        else:
            print("다시 입력해주세요.")

# 점검할 취약점 경로 목록 (다양한 보안 취약점들)
vulnerable_paths = [
    # 파일 노출 취약점
    ".git/config",
    ".git/HEAD",
    ".env",
    "web.config",
    "robots.txt",
    "sitemap.xml",
    ".htaccess",
    "wp-config.php",
    "config.php",
    "database.yml",
    "application.properties",
    "application.yml",
    "application.json",
    "settings.py",
    "config.py",
    
    # .NET 관련 설정 파일들
    "appsettings.json",
    "appsettings.Development.json",
    "appsettings.Production.json",
    "appsettings.Staging.json",
    "appsettings.AWS.json",
    "appsettings.Docker.json",
    "appsettings.Docker-Dev.json",
    "appsettings.Naver.json",
    "appsettings.Azure.json",
    "appsettings.Local.json",
    "appsettings.Test.json",
    "appsettings.Release.json",
    "appsettings.Debug.json",
    "web.config",
    "web.config.bak",
    "web.config.backup",
    "machine.config",
    "global.asax",
    "global.asax.cs",
    "packages.config",
    "nuget.config",
    ".csproj",
    ".sln",
    "project.json",
    "project.lock.json",
    "launchSettings.json",
    "Properties/",
    "Properties/launchSettings.json",
    "Properties/AssemblyInfo.cs",
    "Properties/Resources.resx",
    "Properties/Settings.settings",
    
    # 백업 파일들
    "backup.zip",
    "backup.tar.gz",
    "backup.sql",
    "db_backup.sql",
    "site_backup.zip",
    "backup/",
    "backups/",
    
    # 로그 파일들
    "logs/",
    "log/",
    "error.log",
    "access.log",
    "debug.log",
    "app.log",
    "*.log",
    "Logs/",
    "Log/",
    
    # 임시 파일들
    "temp/",
    "tmp/",
    "cache/",
    ".cache/",
    "Temp/",
    "Tmp/",
    "Cache/",
    
    # 관리자 페이지들
    "admin/",
    "administrator/",
    "manage/",
    "management/",
    "panel/",
    "cpanel/",
    "wp-admin/",
    "admin.php",
    "login.php",
    "admin.html",
    "admin.aspx",
    "Admin/",
    "Administrator/",
    "Manage/",
    "Management/",
    "Panel/",
    
    # API 엔드포인트들
    "api/",
    "api/v1/",
    "api/v2/",
    "rest/",
    "graphql",
    "swagger/",
    "swagger-ui/",
    "api-docs/",
    "docs/",
    "Api/",
    "API/",
    "Rest/",
    "REST/",
    "GraphQL",
    "Swagger/",
    "Docs/",
    
    # 개발 도구들
    "phpinfo.php",
    "info.php",
    "test.php",
    "debug.php",
    "console/",
    "debugger/",
    "Console/",
    "Debugger/",
    "Test/",
    "test/",
    "Debug/",
    "debug/",
    
    # 경로 탐색 테스트 (실제 파일 접근 시도 아님)
    "../etc/passwd",
    "../../etc/passwd",
    "../../../etc/passwd",
    "..\\..\\..\\windows\\system32\\drivers\\etc\\hosts",
    "....//....//....//etc/passwd",
    "..%2F..%2F..%2Fetc%2Fpasswd",
    "..%5C..%5C..%5Cwindows%5Csystem32%5Cdrivers%5Cetc%5Chosts",
    
    # 일반적인 취약한 파일들
    "config.json",
    "config.xml",
    "settings.json",
    "database.json",
    "secrets.json",
    "credentials.json",
    "password.txt",
    "passwords.txt",
    "users.txt",
    "admin.txt",
    "Config.json",
    "Settings.json",
    "Database.json",
    "Secrets.json",
    "Credentials.json",
    
    # 웹 서버 정보
    "server-status",
    "server-info",
    "status",
    "info",
    "Server-Status",
    "Server-Info",
    "Status",
    "Info",
    
    # 기타 민감한 파일들
    ".DS_Store",
    "Thumbs.db",
    "desktop.ini",
    ".svn/",
    ".hg/",
    ".bzr/",
    "CVS/",
    "RCS/",
    "SCCS/",
    
    # 클라우드 설정 파일들
    ".aws/",
    "aws.json",
    "gcp.json",
    "azure.json",
    "cloud.json",
    "Aws.json",
    "Gcp.json",
    "Azure.json",
    "Cloud.json",
    
    # 도커 관련
    "Dockerfile",
    "docker-compose.yml",
    "docker-compose.yaml",
    ".dockerignore",
    "Dockerfile.dev",
    "Dockerfile.prod",
    "docker-compose.dev.yml",
    "docker-compose.prod.yml",
    
    # CI/CD 관련
    ".github/",
    ".gitlab-ci.yml",
    "Jenkinsfile",
    "travis.yml",
    "circle.yml",
    ".github/workflows/",
    ".gitlab/",
    "azure-pipelines.yml",
    "appveyor.yml",
    
    # 패키지 매니저 파일들
    "package.json",
    "composer.json",
    "requirements.txt",
    "Pipfile",
    "poetry.lock",
    "yarn.lock",
    "package-lock.json",
    "composer.lock",
    "Package.json",
    "Composer.json",
    "Requirements.txt",
    
    # 추가 보안 취약점들
    "health",
    "health/",
    "healthcheck",
    "healthcheck/",
    "ping",
    "ping/",
    "status/",
    "metrics",
    "metrics/",
    "monitoring",
    "monitoring/",
    "Health",
    "HealthCheck",
    "Ping",
    "Status",
    "Metrics",
    "Monitoring",
    
    # 데이터베이스 관련
    "db/",
    "database/",
    "sql/",
    "mysql/",
    "postgres/",
    "mongo/",
    "redis/",
    "Db/",
    "Database/",
    "Sql/",
    "MySql/",
    "Postgres/",
    "Mongo/",
    "Redis/",
    
    # 파일 업로드 관련
    "upload/",
    "uploads/",
    "files/",
    "images/",
    "media/",
    "assets/",
    "Upload/",
    "Uploads/",
    "Files/",
    "Images/",
    "Media/",
    "Assets/",
    
    # 세션/쿠키 관련
    "session/",
    "sessions/",
    "cookie/",
    "cookies/",
    "auth/",
    "authentication/",
    "Session/",
    "Sessions/",
    "Cookie/",
    "Cookies/",
    "Auth/",
    "Authentication/"
]

def check_vulnerability(base_url, path):
    try:
        full_url = base_url + path
        response = requests.get(full_url, timeout=10)
        
        if response.status_code == 200:
            content_preview = response.text[:200] if response.text else "빈 응답"
            print(f"[취약점 발견] {full_url}")
            print(f"   응답 코드: {response.status_code}")
            print(f"   내용 미리보기: {content_preview}...")
            print(f"   응답 크기: {len(response.content)} bytes")
            return True
        elif response.status_code == 403:
            print(f"[접근 거부] {full_url} - 응답 코드: {response.status_code}")
            return False
        elif response.status_code == 404:
            print(f"[안전] {full_url} - 응답 코드: {response.status_code}")
            return False
        else:
            print(f"[주의] {full_url} - 응답 코드: {response.status_code}")
            return False
            
    except requests.exceptions.Timeout:
        print(f"[타임아웃] {full_url} - 요청 시간 초과")
        return False
    except requests.exceptions.RequestException as e:
        print(f"[오류] {full_url} - 연결 실패: {e}")
        return False

def main():
    # 대상 URL 입력받기
    url = get_target_url()
    
    print("\n🔍 웹 보안 취약점 점검 시작...")
    print(f"대상 URL: {url}")
    print(f"점검할 경로 수: {len(vulnerable_paths)}")
    print("-" * 50)
    
    vulnerable_count = 0
    start_time = time.time()
    
    for i, path in enumerate(vulnerable_paths, 1):
        print(f"[{i}/{len(vulnerable_paths)}] 점검 중: {path}")
        if check_vulnerability(url, path):
            vulnerable_count += 1
        time.sleep(0.5)  # 서버 부하 방지를 위한 지연
    
    end_time = time.time()
    duration = end_time - start_time
    
    print("-" * 50)
    print(f"📊 점검 완료!")
    print(f"총 점검 시간: {duration:.2f}초")
    print(f"발견된 취약점: {vulnerable_count}개")
    print(f"점검된 경로: {len(vulnerable_paths)}개")
    
    if vulnerable_count > 0:
        print("⚠️  취약점이 발견되었습니다. 즉시 조치가 필요합니다!")
    else:
        print("✅ 발견된 취약점이 없습니다.")

if __name__ == "__main__":
    main()