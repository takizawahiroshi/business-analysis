FROM node:18-alpine

WORKDIR /app

# package.jsonをコピーしてインストール
COPY frontend/package*.json ./

RUN npm install

# ソースコードをコピー
COPY frontend/src ./src
COPY frontend/public ./public
COPY frontend/tsconfig.json ./
COPY frontend/.env.example ./.env

# ポート3000を公開
EXPOSE 3000

# 起動コマンド
CMD ["npm", "start"]
