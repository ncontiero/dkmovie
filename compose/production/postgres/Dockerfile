FROM docker.io/postgres:19@sha256:a3b48114862b375a73475637947e96ac529f8833eb805f85e9b3c7257e5f03e8

COPY ./compose/production/postgres/maintenance /usr/local/bin/maintenance
RUN chmod +x /usr/local/bin/maintenance/*
RUN mv /usr/local/bin/maintenance/* /usr/local/bin \
  && rmdir /usr/local/bin/maintenance
