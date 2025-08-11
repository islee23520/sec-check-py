# 🔍 Web Security Vulnerability Scanner

[한국어 버전은 아래를 참조하세요](#-웹-보안-취약점-점검-도구)

This tool is a Python script that automatically scans web applications for common security vulnerabilities.

## 📋 Features

- **File Exposure Vulnerability Check**: Detects exposure of sensitive configuration files
- **Admin Panel Detection**: Discovers hidden admin pages or panels
- **API Endpoint Check**: Identifies exposed API documentation or endpoints
- **Backup File Detection**: Finds exposed backup or temporary files
- **Development Tool Check**: Detects exposed debug pages or development tools
- **Path Traversal Vulnerability**: Checks for directory traversal vulnerabilities

## 🚀 Usage

```bash
cd Sec-Check
python sec-test.py
```

After running, enter the target URL and the vulnerability scan will start automatically.

## 📁 Scan Targets

### Configuration Files
- `.env`, `web.config`, `robots.txt`, `sitemap.xml`
- `.NET` related configuration files (`appsettings.json`, `web.config`, etc.)
- Database configuration files

### Admin Pages
- `admin/`, `administrator/`, `manage/`, `panel/`, etc.

### API Endpoints
- `api/`, `swagger/`, `docs/`, `graphql`, etc.

### Backup and Log Files
- `backup/`, `logs/`, `*.log`, etc.

### Development Tools
- `phpinfo.php`, `debug.php`, `console/`, etc.

## ⚠️ Important Notice

- **Legal Responsibility**: This tool should only be used on **websites you own or have explicit permission to test**.
- **Server Load**: Scanning may cause server load, so use with caution in production environments.
- **False Positives**: Not all discovered paths may be actual vulnerabilities.

## 🔧 Requirements

- Python 3.6+
- `requests` library

## 📦 Installation

```bash
pip install requests
```

## 📊 Output Example

```
🔍 Web Security Vulnerability Scanner
==================================================
Enter target URL (e.g., https://example.com/): https://example.com/
Is the target URL 'https://example.com/' correct? (y/n): y

🔍 Starting web security vulnerability scan...
Target URL: https://example.com/
Number of paths to scan: 300
--------------------------------------------------
[1/300] Scanning: .git/config
[Safe] https://example.com/.git/config - Response code: 404
[2/300] Scanning: .env
[Vulnerability Found] https://example.com/.env
   Response code: 200
   Content preview: DATABASE_URL=mysql://user:pass@localhost/db...
   Response size: 156 bytes
...
```

## 🛡️ Security Recommendations

If vulnerabilities are found:

1. **Immediate Access Blocking**: Block access to the discovered files or directories
2. **Remove Sensitive Information**: Immediately change any exposed sensitive information
3. **Strengthen Security Settings**: Block access to sensitive files through web server configuration
4. **Regular Scanning**: Perform periodic security scans

## 📝 License

This tool should only be used for educational and security research purposes.

## 🤝 Contributing

Bug reports and improvement suggestions are always welcome!

---

# 🔍 웹 보안 취약점 점검 도구

[English version above](#-web-security-vulnerability-scanner)

이 도구는 웹 애플리케이션의 일반적인 보안 취약점을 자동으로 점검하는 Python 스크립트입니다.

## 📋 기능

- **파일 노출 취약점 점검**: 민감한 설정 파일들의 노출 여부 확인
- **관리자 페이지 탐지**: 숨겨진 관리자 페이지나 패널 탐지
- **API 엔드포인트 점검**: 노출된 API 문서나 엔드포인트 확인
- **백업 파일 탐지**: 백업 파일이나 임시 파일의 노출 확인
- **개발 도구 점검**: 디버그 페이지나 개발 도구의 노출 확인
- **경로 탐색 취약점**: 디렉토리 트래버설 취약점 점검

## 🚀 사용법

```bash
cd Sec-Check
python sec-test.py
```

실행 후 대상 URL을 입력하면 자동으로 취약점 점검이 시작됩니다.

## 📁 점검 대상

### 설정 파일들
- `.env`, `web.config`, `robots.txt`, `sitemap.xml`
- `.NET` 관련 설정 파일들 (`appsettings.json`, `web.config` 등)
- 데이터베이스 설정 파일들

### 관리자 페이지
- `admin/`, `administrator/`, `manage/`, `panel/` 등

### API 엔드포인트
- `api/`, `swagger/`, `docs/`, `graphql` 등

### 백업 및 로그 파일
- `backup/`, `logs/`, `*.log` 등

### 개발 도구
- `phpinfo.php`, `debug.php`, `console/` 등

## ⚠️ 주의사항

- **법적 책임**: 이 도구는 **자신이 소유한 웹사이트나 명시적 허가를 받은 웹사이트**에서만 사용하세요.
- **서버 부하**: 점검 중 서버에 부하가 발생할 수 있으므로 운영 환경에서는 주의해서 사용하세요.
- **오탐 가능성**: 모든 발견된 경로가 실제 취약점은 아닐 수 있습니다.

## 🔧 요구사항

- Python 3.6+
- `requests` 라이브러리

## 📦 설치

```bash
pip install requests
```

## 📊 출력 예시

```
🔍 웹 보안 취약점 점검 도구
==================================================
대상 URL을 입력하세요 (예: https://example.com/): https://example.com/
대상 URL이 'https://example.com/' 맞나요? (y/n): y

🔍 웹 보안 취약점 점검 시작...
대상 URL: https://example.com/
점검할 경로 수: 300
--------------------------------------------------
[1/300] 점검 중: .git/config
[안전] https://example.com/.git/config - 응답 코드: 404
[2/300] 점검 중: .env
[취약점 발견] https://example.com/.env
   응답 코드: 200
   내용 미리보기: DATABASE_URL=mysql://user:pass@localhost/db...
   응답 크기: 156 bytes
...
```

## 🛡️ 보안 권장사항

발견된 취약점이 있다면:

1. **즉시 접근 차단**: 해당 파일이나 디렉토리에 대한 접근을 차단
2. **민감 정보 제거**: 노출된 민감한 정보들을 즉시 변경
3. **보안 설정 강화**: 웹 서버 설정을 통해 민감한 파일 접근 차단
4. **정기적 점검**: 주기적으로 보안 점검 수행

## 📝 라이선스

이 도구는 교육 및 보안 연구 목적으로만 사용되어야 합니다.

## 🤝 기여

버그 리포트나 개선 제안은 언제든 환영합니다!
