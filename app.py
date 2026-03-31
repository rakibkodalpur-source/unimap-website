"""
UniMap Consultancy - Flask Web Application
Study Abroad Consultancy Website
Run: python app.py
"""

from flask import Flask, render_template, request, redirect, url_for, flash
import os

app = Flask(__name__)
app.secret_key = 'unimap_secret_key_2024'

# Home Page
@app.route('/')
def home():
    return render_template('home.html', page='home')

# About Page
@app.route('/about')
def about():
    return render_template('about.html', page='about')

# Study Destinations Page
@app.route('/destinations')
def destinations():
    return render_template('destinations.html', page='destinations')

# Services Page
@app.route('/services')
def services():
    return render_template('services.html', page='services')

# Contact Page
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        subject = request.form.get('subject')
        message = request.form.get('message')
        # In production, send email here
        flash('Thank you! Your message has been sent. We will contact you shortly.', 'success')
        return redirect(url_for('contact'))
    return render_template('contact.html', page='contact')

# Blog Page
@app.route('/blog')
def blog():
    return render_template('blog.html', page='blog')

# Apply Now (form submission handler)
@app.route('/apply', methods=['GET', 'POST'])
def apply():
    if request.method == 'POST':
        flash('Application submitted successfully! Our team will reach out within 24 hours.', 'success')
        return redirect(url_for('home'))
    return render_template('apply.html', page='apply')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
