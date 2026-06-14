FROM ubuntu:latest
LABEL authors="devan"

ENTRYPOINT ["top", "-b"]

#choosing python runtime base layer
FROM python:3.10-slim

#setting the internal working directory inside the container
WORKDIR /app

#copy of scripts in side the workldir and installing dependencies

COPY basics_of_fast.py /app/
RUN pip install fastapi

#expose the prot over which the api works
EXPOSE 8000

CMD{'uvicorn','app','8000'}