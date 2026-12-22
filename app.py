from flask import Flask, request, render_template, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from flask_mail import Mail, Message

app = Flask(__name__)

app.secret_key = 'super-secret-key-change-this-in-production'

# 1. Database Configuration (SQLite creates a file named 'inquiries.db')
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///inquiries.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# 2. Email Configuration (Using Gmail SMTP as an example)
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'kaurnavu.1105@gmail.com'  # Replace with your email
app.config['MAIL_PASSWORD'] = 'parr svnq vktp lqoz'     # Replace with your App Password
app.config['MAIL_DEFAULT_SENDER'] = 'kaurnavu.1105@gmail.com'
mail = Mail(app)

# 3. Database Model Definition
class WeddingInquiry(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    fullname = db.Column(db.String(100), nullable=False)
    phone = db.Column(db.String(15), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    subject = db.Column(db.String(50), nullable=False)
    message = db.Column(db.Text, nullable=False)

# Create the database tables inside the application context
with app.app_context():
    db.create_all()


@app.route('/')
def home():
    return render_template('index.html')

@app.route('/about')
def about():
    return redirect(url_for('home') + '#about')

@app.route('/gallery')
def gallery():
    return redirect(url_for('home') + '#gallery')

@app.route('/packages')
def packages():
    return redirect(url_for('home') + '#packages')

@app.route('/contact')
def contact_page():
    return redirect(url_for('home') + '#contact')

# 4. Form Processing Route
@app.route('/submit-form', methods=['POST'])
def handle_form():
    try:
        # Extract fields using the 'name' attributes from your HTML input tags
        fullname = request.form.get('fullname')
        phone = request.form.get('Phonenumber')  # Matches name="Phonenumber"
        email = request.form.get('emailAddress') # Matches name="emailAddress"
        subject = request.form.get('subject')
        message = request.form.get('message')

        # Save to SQLite Database
        new_inquiry = WeddingInquiry(
            fullname=fullname, 
            phone=phone, 
            email=email, 
            subject=subject, 
            message=message
        )
        db.session.add(new_inquiry)
        db.session.commit()

        # Construct and Send Email Notification
        email_recipient = "kaurnavu.1105@gmail.com"  # Destination email from your footer
        msg = Message(
            subject=f"New Wedding Inquiry: {subject}",
            recipients=[email_recipient]
        )
        msg.body = f"""
        You have received a new wedding inquiry!
        
        Full Name: {fullname}
        Phone Number: {phone}
        Email Address: {email}
        Inquiry Type: {subject}
        
        Message:
        {message}
        """
        mail.send(msg)

        # Success Action (Redirect to an index page or a simple thank you message)
        return "Success", 200

    except Exception as e:
        return f"<h3>An error occurred while processing your form: {str(e)}</h3>", 500

if __name__ == '__main__':
    app.run(debug=True)


