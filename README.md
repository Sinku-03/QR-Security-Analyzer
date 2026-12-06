# 🔐 QR Security Analyzer

QR Security Analyzer is a Flask-based web application designed to analyze QR codes before users visit the links contained inside them.

The application extracts content from a QR code and checks URLs for potentially suspicious characteristics such as URL shorteners, suspicious keywords, IP-based URLs, unusual ports, excessive subdomains, punycode, and other indicators. It also integrates with the VirusTotal API to check URL reputation.

## 🌐 Live Demo

The application is deployed online using Render.

👉 **[Open QR Security Analyzer](https://qr-security-analyzer.onrender.com)**

> The application is currently hosted on Render's free instance, so the first request may take a few seconds if the server has been inactive.

## ✨ Features

- 📷 Scan QR codes using the device camera
- 🖼️ Upload QR code images in PNG, JPG, or JPEG format
- 🔍 Extract and analyze QR code content
- 🔗 Detect whether the QR code contains a URL
- 🔒 Check whether the URL uses HTTPS
- 🌐 Analyze domain information
- ⚠️ Detect suspicious URL patterns
- 🔗 Detect URL shortening services
- 📍 Detect IP-address-based URLs
- 🧩 Detect excessive subdomains
- 🌍 Detect punycode domains
- 🚨 Detect suspicious/non-standard ports
- `@` symbol detection
- Suspicious keyword detection
- Long URL detection
- Double-slash path detection
- 🛡️ VirusTotal URL reputation checking
- 📊 Risk calculation based on analysis results

## 🛡️ URL Security Checks

When a QR code contains a URL, the analyzer performs multiple security checks including:

| Security Check | Purpose |
|---|---|
| HTTPS Check | Checks whether the website uses HTTPS |
| IP Address Detection | Detects URLs that directly use an IP address |
| Long URL Detection | Flags unusually long URLs |
| Suspicious Keywords | Detects words such as `login`, `verify`, `banking`, `password`, `wallet`, and `payment` |
| URL Shortener Detection | Detects services such as Bitly and TinyURL |
| @ Symbol Detection | Detects potentially misleading URL structures |
| Subdomain Analysis | Detects excessive subdomains |
| Punycode Detection | Detects `xn--` domains that may be used for look-alike domains |
| Port Analysis | Detects non-standard HTTP/HTTPS ports |
| Double Slash Detection | Detects unusual double slashes inside URL paths |

## 🦠 VirusTotal Integration

The project uses the **VirusTotal API v3** to retrieve existing reputation information about URLs.

When information is available, the analyzer can display statistics including:

- Malicious detections
- Suspicious detections
- Harmless detections
- Undetected results
- Timeout results

The VirusTotal API key is stored using an environment variable and is not included directly in the source code.

## 🛠️ Technologies Used

- **Python**
- **Flask**
- **HTML**
- **CSS**
- **JavaScript**
- **OpenCV**
- **Requests**
- **python-dotenv**
- **VirusTotal API**
- **Gunicorn**
- **Render**
- **Git & GitHub**

## 📁 Project Structure

```text
QR-Security-Analyzer/
│
├── app.py
├── security_analyzer.py
├── url_analyzer.py
├── domain_analyzer.py
├── reputation_analyzer.py
├── risk_engine.py
│
├── templates/
│   ├── index.html
│   └── camera_result.html
│
├── static/
│   ├── css/
│   └── js/
│
├── uploads/
│
├── test_risk_engine.py
├── test_security_engine.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/Sinku-03/QR-Security-Analyzer.git
```

Move into the project directory:

```bash
cd QR-Security-Analyzer
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

## 🔑 VirusTotal API Setup

Create a `.env` file in the main project directory.

Add your VirusTotal API key:

```env
VT_API_KEY=your_virustotal_api_key
```

Do not upload your `.env` file or API key to GitHub.

## ▶️ Run the Application

Start the Flask application:

```bash
python app.py
```

Then open:

```text
http://127.0.0.1:5000
```

in your browser.

## 🚀 Deployment

The project is deployed using **Render** with Gunicorn as the production server.

Start command:

```bash
gunicorn app:app
```

The VirusTotal API key is configured securely using Render environment variables.

## 🧪 Testing

The project includes tests for the security analysis and risk calculation components:

```text
test_security_engine.py
test_risk_engine.py
```

## ⚠️ Disclaimer

This project is intended for educational and security-awareness purposes.

The risk analysis is based on URL characteristics and available reputation information. A URL being marked as low risk does not guarantee that the website is completely safe. Users should still exercise caution when opening unknown QR codes and links.

## 👨‍💻 Author

**Vivek Sinku**

- GitHub: [Sinku-03](https://github.com/Sinku-03)
- LinkedIn: [Vivek Sinku](https://www.linkedin.com/in/vivek-sinku/)

---

⭐ If you found this project useful, consider giving the repository a star.
