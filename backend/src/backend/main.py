from fastapi import FastAPI
from sqlalchemy.orm import Session

from backend.database import engine
from backend.models import Option, Poll
from backend.schemas import PollCreate, PollRead

app = FastAPI()


@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/polls", response_model=PollRead, status_code=201)
def create_poll(data: PollCreate):
    with Session(engine) as session:
        poll = Poll(
            title=data.title,          # 1
            description=data.description,    # 2
            options=[Option(text=t) for t in data.options],        # 3
            #make an Option with this text, for each t in the list
        )
        # 4. add poll to the session
        session.add(poll) #line it up to be saved
        session.commit() #write to postgres
        # 5. commit
        return PollRead.model_validate(poll)