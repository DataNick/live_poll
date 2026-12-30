from fastapi import FastAPI, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from backend.database import engine
from backend.models import Option, Poll, Vote
from backend.schemas import PollCreate, PollRead, VoteCreate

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

@app.post("/polls/{poll_id}/votes", status_code=201)
def create_vote(poll_id: int, data: VoteCreate):
    with Session(engine) as session:
        option = session.get(Option, data.option_id)
        if option is None or option.poll_id != poll_id:
            raise HTTPException(status_code=404, detail="Option not found in this poll.")

        vote = Vote(voter_id=data.voter_id, poll_id=poll_id, option_id=data.option_id)

        try:
            session.add(vote)
            session.commit()
        except IntegrityError:
            raise HTTPException(status_code=409, detail="You already voted on this poll.")

        return {"option_id": data.option_id}