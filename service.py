from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    if not date_string.strip():
        return datetime.now()
    from fastapi import HTTPException

    # ISO format with timezone handling
    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            pass
    # supported datetime formats
    formats_to_try = [
        "%Y-%m-%dT%H:%M:%S.%f",
        "%Y-%m-%dT%H:%M:%S",
        "%Y-%m-%d %H:%M:%S.%f",
        "%Y-%m-%d %H:%M:%S",
        "%Y-%m-%d",
        "%d-%m-%YT%H:%M:%S",
        "%d-%m-%Y %H:%M:%S",
        "%d-%m-%Y",
    ]
    for fmt in formats_to_try:
        try:
            return datetime.strptime(date_string, fmt)
        except ValueError:
            continue

    raise HTTPException(
        status_code=422,
        detail=f"Improper format in datetime: {date_string}. Expected formats: ISO 8601, YYYY-MM-DD [HH:MM:SS[.ffffff]], or DD-MM-YYYY [HH:MM:SS]",
    )


async def get_remedies(request: Request, db: Session):

    query = db.query(models.Remedies)

    remedies_all = query.all()
    remedies_all = (
        [new_data.to_dict() for new_data in remedies_all]
        if remedies_all
        else remedies_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"remedies_all": remedies_all},
    }
    return res


async def get_remedies_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Remedies)
    query = query.filter(and_(models.Remedies.id == id))

    remedies_one = query.first()

    remedies_one = (
        (
            remedies_one.to_dict()
            if hasattr(remedies_one, "to_dict")
            else vars(remedies_one)
        )
        if remedies_one
        else remedies_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"remedies_one": remedies_one},
    }
    return res


async def get_astrologers(request: Request, db: Session):

    query = db.query(models.Astrologers)

    astrologers_all = query.all()
    astrologers_all = (
        [new_data.to_dict() for new_data in astrologers_all]
        if astrologers_all
        else astrologers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"astrologers_all": astrologers_all},
    }
    return res


async def post_astrologers(
    request: Request,
    db: Session,
    raw_data: schemas.PostAstrologers,
):
    name: str = raw_data.name
    specialties: str = raw_data.specialties
    price_per_minute: float = raw_data.price_per_minute
    rating_avg: float = raw_data.rating_avg
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "rating_avg": rating_avg,
        "specialties": specialties,
        "created_at_dt": created_at_dt,
        "price_per_minute": price_per_minute,
    }
    new_astrologers = models.Astrologers(**record_to_be_added)
    db.add(new_astrologers)
    db.commit()
    # db.refresh(new_astrologers)
    astrologers_inserted_record = new_astrologers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"astrologers_inserted_record": astrologers_inserted_record},
    }
    return res


async def put_astrologers_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutAstrologersId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    specialties: str = raw_data.specialties
    price_per_minute: float = raw_data.price_per_minute
    rating_avg: float = raw_data.rating_avg
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Astrologers)
    query = query.filter(and_(models.Astrologers.id == id))
    astrologers_edited_record = query.first()

    if astrologers_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "rating_avg": rating_avg,
            "specialties": specialties,
            "created_at_dt": created_at_dt,
            "price_per_minute": price_per_minute,
        }.items():
            setattr(astrologers_edited_record, key, value)

        db.commit()

        # db.refresh(astrologers_edited_record)

        astrologers_edited_record = (
            astrologers_edited_record.to_dict()
            if hasattr(astrologers_edited_record, "to_dict")
            else vars(astrologers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"astrologers_edited_record": astrologers_edited_record},
    }
    return res


async def delete_astrologers_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Astrologers)
    query = query.filter(and_(models.Astrologers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        astrologers_deleted = record_to_delete.to_dict()
    else:
        astrologers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"astrologers_deleted": astrologers_deleted},
    }
    return res


async def get_consultations_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Consultations)
    query = query.filter(and_(models.Consultations.id == id))

    consultations_one = query.first()

    consultations_one = (
        (
            consultations_one.to_dict()
            if hasattr(consultations_one, "to_dict")
            else vars(consultations_one)
        )
        if consultations_one
        else consultations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"consultations_one": consultations_one},
    }
    return res


async def post_remedies(
    request: Request,
    db: Session,
    raw_data: schemas.PostRemedies,
):
    name: str = raw_data.name
    category: str = raw_data.category
    price: float = raw_data.price
    description: str = raw_data.description
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "name": name,
        "price": price,
        "category": category,
        "description": description,
        "created_at_dt": created_at_dt,
    }
    new_remedies = models.Remedies(**record_to_be_added)
    db.add(new_remedies)
    db.commit()
    # db.refresh(new_remedies)
    remedies_inserted_record = new_remedies.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"remedies_inserted_record": remedies_inserted_record},
    }
    return res


async def put_remedies_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutRemediesId,
):
    id: Union[int, float] = raw_data.id
    name: str = raw_data.name
    category: str = raw_data.category
    price: float = raw_data.price
    description: str = raw_data.description
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Remedies)
    query = query.filter(and_(models.Remedies.id == id))
    remedies_edited_record = query.first()

    if remedies_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "price": price,
            "category": category,
            "description": description,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(remedies_edited_record, key, value)

        db.commit()

        # db.refresh(remedies_edited_record)

        remedies_edited_record = (
            remedies_edited_record.to_dict()
            if hasattr(remedies_edited_record, "to_dict")
            else vars(remedies_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"remedies_edited_record": remedies_edited_record},
    }
    return res


async def delete_remedies_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Remedies)
    query = query.filter(and_(models.Remedies.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        remedies_deleted = record_to_delete.to_dict()
    else:
        remedies_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"remedies_deleted": remedies_deleted},
    }
    return res


async def get_reviews(request: Request, db: Session):

    query = db.query(models.Reviews)

    reviews_all = query.all()
    reviews_all = (
        [new_data.to_dict() for new_data in reviews_all] if reviews_all else reviews_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_all": reviews_all},
    }
    return res


async def put_reviews_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutReviewsId,
):
    id: Union[int, float] = raw_data.id
    consultation_id: Union[int, float] = raw_data.consultation_id
    rating: Union[int, float] = raw_data.rating
    comment: str = raw_data.comment
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))
    reviews_edited_record = query.first()

    if reviews_edited_record:
        for key, value in {
            "id": id,
            "rating": rating,
            "comment": comment,
            "created_at_dt": created_at_dt,
            "consultation_id": consultation_id,
        }.items():
            setattr(reviews_edited_record, key, value)

        db.commit()

        # db.refresh(reviews_edited_record)

        reviews_edited_record = (
            reviews_edited_record.to_dict()
            if hasattr(reviews_edited_record, "to_dict")
            else vars(reviews_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_edited_record": reviews_edited_record},
    }
    return res


async def delete_reviews_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        reviews_deleted = record_to_delete.to_dict()
    else:
        reviews_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_deleted": reviews_deleted},
    }
    return res


async def get_users(request: Request, db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def post_users(
    request: Request,
    db: Session,
    raw_data: schemas.PostUsers,
):
    email: str = raw_data.email
    password: str = raw_data.password
    birth_data: str = raw_data.birth_data
    wallet_balance: float = raw_data.wallet_balance
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "password": password,
        "birth_data": birth_data,
        "created_at_dt": created_at_dt,
        "wallet_balance": wallet_balance,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def delete_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_consultations(request: Request, db: Session):

    query = db.query(models.Consultations)

    consultations_all = query.all()
    consultations_all = (
        [new_data.to_dict() for new_data in consultations_all]
        if consultations_all
        else consultations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"consultations_all": consultations_all},
    }
    return res


async def get_astrologers_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Astrologers)
    query = query.filter(and_(models.Astrologers.id == id))

    astrologers_one = query.first()

    astrologers_one = (
        (
            astrologers_one.to_dict()
            if hasattr(astrologers_one, "to_dict")
            else vars(astrologers_one)
        )
        if astrologers_one
        else astrologers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"astrologers_one": astrologers_one},
    }
    return res


async def put_consultations_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutConsultationsId,
):
    id: Union[int, float] = raw_data.id
    user_id: Union[int, float] = raw_data.user_id
    astrologer_id: Union[int, float] = raw_data.astrologer_id
    type: str = raw_data.type
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Consultations)
    query = query.filter(and_(models.Consultations.id == id))
    consultations_edited_record = query.first()

    if consultations_edited_record:
        for key, value in {
            "id": id,
            "type": type,
            "status": status,
            "user_id": user_id,
            "astrologer_id": astrologer_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(consultations_edited_record, key, value)

        db.commit()

        # db.refresh(consultations_edited_record)

        consultations_edited_record = (
            consultations_edited_record.to_dict()
            if hasattr(consultations_edited_record, "to_dict")
            else vars(consultations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"consultations_edited_record": consultations_edited_record},
    }
    return res


async def delete_consultations_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Consultations)
    query = query.filter(and_(models.Consultations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        consultations_deleted = record_to_delete.to_dict()
    else:
        consultations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"consultations_deleted": consultations_deleted},
    }
    return res


async def get_users_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def put_users_id(
    request: Request,
    db: Session,
    raw_data: schemas.PutUsersId,
):
    id: Union[int, float] = raw_data.id
    email: str = raw_data.email
    password: str = raw_data.password
    birth_data: str = raw_data.birth_data
    wallet_balance: float = raw_data.wallet_balance
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "password": password,
            "birth_data": birth_data,
            "created_at_dt": created_at_dt,
            "wallet_balance": wallet_balance,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_reviews_id(request: Request, db: Session, id: Union[int, float]):

    query = db.query(models.Reviews)
    query = query.filter(and_(models.Reviews.id == id))

    reviews_one = query.first()

    reviews_one = (
        (
            reviews_one.to_dict()
            if hasattr(reviews_one, "to_dict")
            else vars(reviews_one)
        )
        if reviews_one
        else reviews_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_one": reviews_one},
    }
    return res


async def post_reviews(
    request: Request,
    db: Session,
    raw_data: schemas.PostReviews,
):
    consultation_id: Union[int, float] = raw_data.consultation_id
    rating: Union[int, float] = raw_data.rating
    comment: str = raw_data.comment
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "rating": rating,
        "comment": comment,
        "created_at_dt": created_at_dt,
        "consultation_id": consultation_id,
    }
    new_reviews = models.Reviews(**record_to_be_added)
    db.add(new_reviews)
    db.commit()
    # db.refresh(new_reviews)
    reviews_inserted_record = new_reviews.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"reviews_inserted_record": reviews_inserted_record},
    }
    return res


async def post_consultations(
    request: Request,
    db: Session,
    raw_data: schemas.PostConsultations,
):
    user_id: Union[int, float] = raw_data.user_id
    astrologer_id: Union[int, float] = raw_data.astrologer_id
    type: str = raw_data.type
    status: str = raw_data.status
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "type": type,
        "status": status,
        "user_id": user_id,
        "astrologer_id": astrologer_id,
        "created_at_dt": created_at_dt,
    }
    new_consultations = models.Consultations(**record_to_be_added)
    db.add(new_consultations)
    db.commit()
    # db.refresh(new_consultations)
    consultations_inserted_record = new_consultations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"consultations_inserted_record": consultations_inserted_record},
    }
    return res
