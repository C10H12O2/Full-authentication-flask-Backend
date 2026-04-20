from app import app, bcrypt
from models import db, User, Expense

with app.app_context():
    Expense.query.delete()
    User.query.delete()
    db.session.commit()
    
    u1 = User(
        username = 'Gene',
        email = 'Gene.test@fakemail.com',
        password = bcrypt.generate_password('password678').decode('utf-8')
    )
    u2 = User(
        username = 'Grace',
        email = 'Grace.test@fakemail.com',
        password = bcrypt.generate_password('password456').decode('utf-8')
    )
    
    db.session.add_all([u1, u2])
    db.session.commit()