FROM python:3.14-alpine

ARG UNAME=archsim
ARG UID=1000
ARG GID=1000
ARG SHELL=sh

RUN apk --update add nodejs-lts npm bash

RUN addgroup -g ${GID} ${UNAME}
RUN adduser -D -u ${UID} -G ${UNAME} -s /bin/${SHELL} ${UNAME}

USER $UNAME

WORKDIR /usr/src/app
COPY --chown=${UNAME}:${UNAME} pyproject.toml ./
COPY --chown=${UNAME}:${UNAME} package.json ./
COPY --chown=${UNAME}:${UNAME} package-lock.json ./
RUN pip install --upgrade pip && pip install --group dev
RUN npm install

EXPOSE 4173
