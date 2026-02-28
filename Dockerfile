FROM python:3.9-alpine

RUN apk add --no-cache postgresql-client

WORKDIR /booking

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

RUN chmod a+x /booking/docker/*.sh

RUN ls -la /booking/docker/