from sqlalchemy import ForeignKey, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

class Base(DeclarativeBase):
  pass

class Poll(Base):                 # a model, because it inherits from Base
    __tablename__ = "polls"       # the table's name in Postgres

    id: Mapped[int] = mapped_column(primary_key=True)
    # whole number, unique per row, filled in by Postgres

    title: Mapped[str]
    # text, required (NOT NULL)

    description: Mapped[str | None]
    # text, can be empty (NULL), because of "| None"

    options: Mapped[list["Option"]] = relationship(back_populates="poll", order_by="Option.id")
    # not a column: the list of this poll's options

class Option(Base):
   __tablename__ = "options"

   id: Mapped[int] = mapped_column(primary_key=True)

   text: Mapped[str]

   poll: Mapped["Poll"] = relationship(back_populates="options")

   poll_id: Mapped[int] = mapped_column(ForeignKey("polls.id"))

class Vote(Base):
   __tablename__ = "votes"
   __table_args__ = (UniqueConstraint("poll_id", "voter_id"),)

   id: Mapped[int] = mapped_column(primary_key=True)
   #voter_id will be a UUID, a long random id that has letters in it:
   # import uuid
   # str(uuid.uuid4())    # "f47ac10b-58cc-4372-a567-0e02b2c3d479"
   voter_id: Mapped[str]

   poll_id: Mapped[int] = mapped_column(ForeignKey("polls.id"))
   option: Mapped["Option"] = relationship()

   option_id: Mapped[int] = mapped_column(ForeignKey("options.id"))