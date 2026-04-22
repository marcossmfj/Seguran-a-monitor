FROM node:18-alpine

WORKDIR /app

COPY package*.json ./
RUN npm install

COPY . .

# Em desenvolvimento, usamos next dev
# Para produção seria npm run build && npm run start
EXPOSE 3000

CMD ["npm", "run", "dev"]
