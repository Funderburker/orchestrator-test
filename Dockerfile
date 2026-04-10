FROM alpine:3.18

WORKDIR /app

COPY hello_world.txt .

CMD ["cat", "hello_world.txt"]
