FROM node:24-slim

ENV PNPM_HOME="/pnpm"
ENV PATH="$PNPM_HOME:$PATH"
RUN corepack enable

WORKDIR /app

COPY package.json ./
RUN pnpm install

COPY . .

ENV PORT=80
ENV HOST=0.0.0.0

EXPOSE 80

RUN pnpm run build

CMD ["node", ".output/server/index.mjs"]
