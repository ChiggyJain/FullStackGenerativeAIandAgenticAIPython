
FROM node:20.17.0-alpine3.19

### copying source code file into docker image
### copying source code file into destination
COPY index.js /home/nodejs_app/index.js
COPY package-lock.json /home/nodejs_app/package-lock.json
COPY package.json /home/nodejs_app/package.json

WORKDIR /home/nodejs_app/

RUN npm install

## single port expose
EXPOSE 3000

## multiple port expose
#EXPOSE 3000 4000 8000

## port expose in given range
#EXPOSE 3000-3010


CMD ["npm", "start"]

