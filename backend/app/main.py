from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.orm import Session

from . import models
from .database import Base, engine, get_db
from .schemas import PetResponse, TutorResponse


def criar_banco_de_dados() -> None:
    Base.metadata.create_all(bind=engine)
    with Session(engine) as database:
        if database.scalar(select(models.Tutor.id).limit(1)) is None:
            tutores = [
                models.Tutor(nome="Ana", telefone="47999990000"),
                models.Tutor(nome="Carlos", telefone="47988880000"),
            ]
            database.add_all(tutores)
            database.flush()
            database.add_all(
                [
                    models.Pet(nome="Safira", especie="Cachorro", tutor_id=tutores[0].id),
                    models.Pet(nome="Nino", especie="Gato", tutor_id=tutores[0].id),
                ]
            )
            database.commit()


@asynccontextmanager
async def lifespan(_: FastAPI):
    criar_banco_de_dados()
    yield


app = FastAPI(
    title="Hotel Pet API",
    description="API de consulta de tutores e pets do hotel pet.",
    version="1.0.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["GET"],
    allow_headers=["*"],
)


@app.get("/listartutores", response_model=list[TutorResponse], include_in_schema=False)
@app.get("/tutores", response_model=list[TutorResponse], name="listartutores")
def listartutores(database: Session = Depends(get_db)):
    return database.scalars(select(models.Tutor).order_by(models.Tutor.id)).all()


@app.get("/listarpets", response_model=list[PetResponse], include_in_schema=False)
@app.get("/pets", response_model=list[PetResponse], name="listarpets")
def listarpets(database: Session = Depends(get_db)):
    return database.scalars(select(models.Pet).order_by(models.Pet.id)).all()


@app.get(
    "/consultartutor/{tutor_id}",
    response_model=TutorResponse,
    include_in_schema=False,
)
@app.get("/tutores/{tutor_id}", response_model=TutorResponse, name="consultartutor")
def consultartutor(tutor_id: int, database: Session = Depends(get_db)):
    tutor = database.get(models.Tutor, tutor_id)
    if tutor is None:
        raise HTTPException(status_code=404, detail="Tutor não encontrado")
    return tutor


@app.get(
    "/consultarpet/{pet_id}",
    response_model=PetResponse,
    include_in_schema=False,
)
@app.get("/pets/{pet_id}", response_model=PetResponse, name="consultarpet")
def consultarpet(pet_id: int, database: Session = Depends(get_db)):
    pet = database.get(models.Pet, pet_id)
    if pet is None:
        raise HTTPException(status_code=404, detail="Pet não encontrado")
    return pet