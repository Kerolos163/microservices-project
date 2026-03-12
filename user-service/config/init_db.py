
from config.db import Base, engine  # absolute import
from models import User

# create all tables
Base.metadata.create_all(bind=engine)
print("Tables created successfully")