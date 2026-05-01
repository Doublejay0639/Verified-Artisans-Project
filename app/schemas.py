from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional, Literal, List

class Config:
    from_attributes = True

class BaseUser(BaseModel):
    name: str
    email: EmailStr
    password: str

class ClientRegister(BaseUser):
    pass

class ArtisanRegister(BaseUser):
    skills: List[int]
    location: str

class UserResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    # role: str = "client"
    role: str 
    created_at: datetime

    class Config:
        from_attributes = True


class CategoryResponse(BaseModel):
    name: str

    class Config:
        from_attributes = True


class UserLogin(BaseModel):
    email: EmailStr
    password: str

class ArtisanSkillResponse(BaseModel):
    category: CategoryResponse

    class Config:
        from_attributes = True

    
class ArtisanResponse(BaseModel):
    user: UserResponse
    location: str
    skills: List[ArtisanSkillResponse]

    class Config:
        from_attributes = True

class ArtisanUpdate(BaseModel):
    email: Optional[EmailStr] = None
    password: Optional[str] = None
    location: Optional[str] = None


class ArtisanVerificationUpdate(BaseModel):
    verification_status: Literal["Pending", "Verified", "Rejected"]


class ArtisanVerificationResponse(ArtisanVerificationUpdate):
    artisan_id: int


class ReviewCreate(BaseModel):
    artisan_id: int
    rating: int = Field(..., ge=1, le=5)
    review: str
    booking_id: int


class ReviewResponse(ReviewCreate):
    client_id: int
    review_id: int
    created_at: datetime


class MessageCreate(BaseModel):
    receiver_id: int
    content: str

class MessageOut(BaseModel):
    id: int
    sender_id: int
    receiver_id: int
    content: str
    sent_at: datetime
    delivered_at: Optional[datetime]
    

class PortfolioCreate(BaseModel): #for photos
    image_url: str


class PortfolioResponse(PortfolioCreate):
    id: int
    uploaded_at: datetime


class CertificateCreate(BaseModel):
    file_url: str


class CertificateResponse(CertificateCreate):
    id: int
    uploaded_at: datetime

class ArtisanSearchQuery(BaseModel):
    query: Optional[str] = None
    location: Optional[str] = None
    minimum_rating: Optional[int] = Field(None, ge=1, le=5)

class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    id: Optional[str] = None


# Login Endpoint:
# /POST login


# Client:
# /POST /users/register/client
# /POST bookings
# /POST messages
# /POST reviews
# /GET users/me
# /GET artisans
# /GET bookings

# Artisan:
# /POST /users/register/artisan
# /PATCH artisans/me
# /POST certificates
# /POST photos
# /GET messages
# /GET bookings
# /GET /artisans/me

# Admin:
# /PATCH artisans/{id}
# GET /artisans/{id}