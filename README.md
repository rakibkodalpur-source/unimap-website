# UniMap Consultancy Website

A fully functional, modern, SEO-optimized Study Abroad Consultancy website built with Flask (Python), HTML5, CSS3, and JavaScript.

## 🚀 Quick Start

### 1. Install Python
Make sure Python 3.8+ is installed: https://www.python.org/downloads/

### 2. Clone / Download Project
Place the `unimap-website` folder anywhere on your computer.

### 3. Create Virtual Environment (Recommended)
```bash
cd unimap-website
python -m venv venv

# Windows:
venv\Scripts\activate

# Mac/Linux:
source venv/bin/activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the Website
```bash
python app.py
```

### 6. Open in Browser
Visit: **http://localhost:5000**

---

## 📁 Project Structure

```
unimap-website/
├── app.py                  # Flask backend - all routes
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── templates/
│   ├── base.html          # Base template (navbar, footer)
│   ├── home.html          # Home page
│   ├── about.html         # About Us page
│   ├── destinations.html  # Study Destinations page
│   ├── services.html      # Services page
│   ├── contact.html       # Contact page
│   ├── blog.html          # Blog page
│   └── apply.html         # Apply Now page
└── static/
    ├── css/
    │   └── style.css      # Main stylesheet
    ├── js/
    │   └── script.js      # Main JavaScript
    └── images/
        └── logo.png       # UniMap logo
```

## 🌐 Pages

| URL | Page |
|-----|------|
| `/` | Home |
| `/about` | About Us |
| `/destinations` | Study Destinations |
| `/services` | Our Services |
| `/contact` | Contact |
| `/blog` | Blog |
| `/apply` | Apply Now |

## ✨ Features

- ✅ Sticky responsive navigation bar
- ✅ Modern hero section with animated particles
- ✅ Country destination cards with flags
- ✅ Tabbed destination detail pages (UK, Canada, Australia, Europe, Malaysia)
- ✅ Testimonial slider (Swiper.js)
- ✅ AOS scroll animations
- ✅ WhatsApp floating button
- ✅ Contact form with Flask backend
- ✅ Google Maps embed
- ✅ SEO optimized (meta tags, semantic HTML, headings)
- ✅ 100% responsive (mobile, tablet, desktop)
- ✅ Blog section for SEO content
- ✅ Apply Now form

## 🎨 Color Palette

- Primary Red: `#CC0000`
- Dark: `#0d0d0d`
- Gold Accent: `#D4A017`
- White: `#ffffff`

## 📧 Contact Information Used

- **Address:** House No #12, Road No# 04, Vatara Kali Mondir Road, Vatara-1212, Dhaka
- **Phone:** +880 1766357703
- **Email:** unimapconsultancybd@gmail.com
- **Apply:** apply.unimap@gmail.com

## 🔧 Customization

- Edit `app.py` to add email sending functionality (use Flask-Mail)
- Update contact info in `templates/base.html` (footer)
- Add real images to `static/images/`
- Deploy to a server like Heroku, PythonAnywhere, or VPS
