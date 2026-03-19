# 🔐 XSS Scanner Tool

A simple yet powerful **Cross-Site Scripting (XSS) Scanner** built using Python.
This tool is designed for **educational purposes** and helps identify potential XSS vulnerabilities in web applications.

---

## 🚀 Features

* 🔍 Website link crawling
* 🎯 Parameter-based XSS detection
* 💉 Payload injection testing
* 📄 Automatic report generation
* ⚡ Fast and lightweight

---

## 🛠️ Tech Stack

* Python
* Requests
* BeautifulSoup
* URL Parsing

---

## 📂 Project Structure

```
xss-scanner/
│
├── main.py          # Main scanner logic
├── crawler.py       # Extracts links from target website
├── payloads.txt     # List of XSS payloads
├── report.txt       # Stores vulnerable URLs (auto-generated)
├── README.md        # Project documentation
```

---

## ⚙️ Installation

1. Clone the repository:

```
git clone https://github.com/your-username/xss-scanner.git
```

2. Navigate to the project folder:

```
cd xss-scanner
```

3. Install dependencies:

```
pip install requests beautifulsoup4
```

---

## ▶️ Usage

Run the tool using:

```
python main.py
```

Enter the target URL when prompted:

```
Enter target URL: http://testphp.vulnweb.com
```

---

## 📊 Example Output

```
[+] Found 50 links

[Scanning] http://example.com/page?id=1
[🔥 XSS FOUND] http://example.com/page?id=<script>alert(1)</script>

[Scanning] http://example.com/home
[SAFE]
```

---

## ⚠️ Disclaimer

This tool is created for **educational and ethical purposes only**.

* Do NOT use this tool on websites without proper authorization.
* The author is not responsible for any misuse or illegal activities.

---

## 💡 Future Improvements

* Form-based XSS detection
* DOM-based XSS (Selenium integration)
* Multi-threading for faster scanning
* GUI interface
* Advanced payload list

---

## 👨‍💻 Author

Developed by **[Your Name]**
Cyber Security Enthusiast 🔐

---

## ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub!
