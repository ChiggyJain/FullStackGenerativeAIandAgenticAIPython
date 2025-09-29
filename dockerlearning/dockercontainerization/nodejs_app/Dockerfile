
FROM node:20.17.0-alpine3.19

WORKDIR /home/nodejs_app/
RUN  apk add --no-cache curl
COPY package*.json .
RUN npm install
COPY index.js index.js
COPY Dockerfile Dockerfile
ENV PORT=8000
EXPOSE 8000
CMD ["npm", "start"]

