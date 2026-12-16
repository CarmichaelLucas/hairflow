FROM python:3.15-alpine

ARG USER_ID=1000
ARG GROUP_ID=1000

RUN apk add --no-cache --virtual .build-deps g++ python3-dev libffi-dev openssl-dev && \
    apk add --no-cache --update python3 && \
    pip install --upgrade pip setuptools

WORKDIR /app

COPY /api/src/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY /api /app

RUN addgroup -g $GROUP_ID usergroup \
    && adduser -D -u $USER_ID -G usergroup docker
RUN chown -R docker:usergroup /app
RUN chmod -R 755 /app
RUN chmod +x /app/bin/entrypoint.sh

USER docker

EXPOSE 3000