from fastapi import APIRouter, HTTPException, status, Depends
from .. import models, schemas, util
from ..database import get_db
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

router = APIRouter(
    prefix="/users",
    tags=['Users']
)


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=schemas.UserResponse)
def registerClient(userInfo: schemas.ClientRegister, db: Session = Depends(get_db)):

    user_query = db.query(models.Users).filter(models.Users.email == userInfo.email)

    user = user_query.first()

    if user:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"Email already exist")
    
    hashedPassword = util.hash(userInfo.password)
    userInfo.password = hashedPassword

    newClient = models.Users(**userInfo.model_dump())
    db.add(newClient)
    db.commit()
    db.refresh(newClient)
    return newClient
    

@router.post("/artisan", status_code=status.HTTP_201_CREATED, response_model=schemas.ArtisanResponse)
def registerArtisan(details: schemas.ArtisanRegister, db: Session = Depends(get_db)):

    try:
        # user = db.query(models.Users).filter(models.Users.email == details.email).first()

        # if user:
        #     raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"Email already exist")
        
        if not details.skills:
            raise HTTPException(status_code=400, detail="At least one skill required")  
        
        #check if the skills the artisan selected from the categories are actually in the categoris table. 
        # SELECT * FROM Categories WHERE id IN details.skills. This means get me the categories where the id matches any of that in the list: details.skills
        # The IN operator is used in the WHERE clause to check if a specified column's value matches any value within a provided list.
        # The IN operator functions as a shorthand for multiple OR  conditions, making queries shorter and more readable.

        skill_ids = list(set(details.skills)) 
        categories = db.query(models.Categories).filter(models.Categories.id.in_(skill_ids)).all()

        if len(categories) != len(skill_ids):
            raise HTTPException(status_code=400, detail="Invalid skill IDs")
        
        hashedPassword = util.hash(details.password)

        newUser = models.Users(email = details.email, name = details.name, password=hashedPassword, role = "Artisan")

        db.add(newUser)
        db.flush()

        newArtisan = models.Artisans(artisan_id = newUser.id, location = details.location)

        db.add(newArtisan)      

        for skill_id in skill_ids:
            db.add(models.ArtisanSkills(
            artisan_id=newUser.id,
            category_id=skill_id))

        db.commit()
        db.refresh(newArtisan)
        return newArtisan

    except IntegrityError:
        db.rollback()
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Email already exists")
    except HTTPException:
        raise
    except Exception:
        db.rollback()
        raise