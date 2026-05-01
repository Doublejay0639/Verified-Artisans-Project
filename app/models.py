from sqlalchemy import Column, Integer, String, Boolean, text, ForeignKey
from .database import Base
from sqlalchemy.sql.sqltypes import TIMESTAMP
from sqlalchemy.orm import relationship
from sqlalchemy import Enum


class Users(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True, nullable=False)
    email = Column(String, nullable=False, unique=True)
    name = Column(String, nullable=False)
    password = Column(String, nullable=False)
    role = Column(Enum("Client", "Artisan", "Admin", name="user_roles"), server_default="Client")
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))

    artisan = relationship("Artisans", back_populates="user", uselist=False)

class Artisans(Base):

    __tablename__ = "artisans"

    artisan_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), primary_key=True, nullable=False)
    location = Column(String, nullable=False)
    verification_status = Column(Enum("Pending", "Verified", "Rejected", name="verification_status"), server_default="Pending")
    created_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))

    user = relationship("Users", back_populates="artisan")
    skills = relationship("ArtisanSkills", back_populates="artisan")


class Messages(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True)
    sender_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    receiver_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    content = Column(String, nullable=False)
    sent_at = Column(TIMESTAMP(timezone=True), nullable=False, server_default=text('now()'))
    delivered_at = Column(TIMESTAMP(timezone=True), nullable=True)
    read_at = Column(TIMESTAMP(timezone=True), nullable=True)  


class Reviews(Base):

    __tablename__ = "reviews"

    review_id = Column(Integer, primary_key=True, nullable=False)
    rating = Column(Integer, nullable=False)
    review = Column(String, nullable=False)
    client_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    artisan_id = Column(Integer, ForeignKey("artisans.artisan_id", ondelete="CASCADE"), nullable=False)
    booking_id = Column(Integer, ForeignKey("bookings.id", ondelete="CASCADE"), nullable=False, unique=True)


class Photos(Base):
    __tablename__ = "photos"

    id = Column(Integer, primary_key=True, nullable=False)
    artisan_id = Column(Integer, ForeignKey("artisans.artisan_id", ondelete="CASCADE"), nullable=False)
    image_url = Column(String, nullable=False)
    uploaded_at = Column(TIMESTAMP(timezone=True), server_default=text('now()'))  


class Certificates(Base):

    __tablename__ = "certificates"

    id = Column(Integer, primary_key=True, nullable=False)
    artisan_id = Column(Integer, ForeignKey("artisans.artisan_id", ondelete="CASCADE"), nullable=False)
    file_url = Column(String, nullable=False)


class Bookings(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True)
    client_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    artisan_id = Column(Integer, ForeignKey("artisans.artisan_id", ondelete="CASCADE"), nullable=False)
    status = Column(Enum("Pending", "Accepted", "Completed", "Cancelled", name="booking_status"), server_default="Pending")
    created_at = Column(TIMESTAMP(timezone=True), server_default=text('now()'))


class Categories(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, nullable=False)
    name = Column(String, nullable=False)

    artisans = relationship("ArtisanSkills", back_populates="category")


class ArtisanSkills(Base):
    __tablename__ = "artisan_skills"

    artisan_id = Column(Integer, ForeignKey("artisans.artisan_id", ondelete="CASCADE"), primary_key=True, nullable=False)
    category_id = Column(Integer, ForeignKey("categories.id", ondelete="CASCADE"), primary_key=True, nullable=False)

    artisan = relationship("Artisans", back_populates="skills")
    category = relationship("Categories", back_populates="artisans")