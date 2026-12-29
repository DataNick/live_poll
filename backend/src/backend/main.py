from fastapi import FastAPI, HTTPException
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

@app.get("/polls/{poll_id}", response_model=PollRead)
def get_poll(poll_id: int):
  #open a database session and close it when the block end
  #engine keeps small set of connections. 
  # need to close them to give them back so new requests won't hang
    with Session(engine) as session:
        #pass in model name to run the check on the relevant table
        #don't need column since get() always searches on primary key
        poll = session.get(Poll, poll_id)
        if poll is None:
          raise HTTPException(status_code=404, detail="Poll not found.") 

        return PollRead.model_validate(poll)

        
        