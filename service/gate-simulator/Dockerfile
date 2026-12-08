FROM node:18-alpine
WORKDIR /app
COPY package.json ./
RUN npm install --omit=dev --no-audit --no-fund
COPY app.js data.json ./
EXPOSE 9999
CMD ["node", "app.js"]
