
FROM node:20-alpine3.19 as base

# stage1: building the code
FROM base as builder
WORKDIR /home/build
COPY package*.json .
COPY tsconfig.json .
RUN npm install
COPY src/ src/
RUN npm run build

# stage2: runnable the code
FROM base as runner
WORKDIR /home/build
COPY --from=builder /home/build/dist dist/
COPY --from=builder /home/build/package*.json .
RUN npm install --omit=dev
CMD ["npm", "start"]









