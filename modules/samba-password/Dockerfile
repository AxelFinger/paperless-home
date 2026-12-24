FROM python:3.13-alpine@sha256:2dafa4c95926379dcc636436837cce19e084c7c42cf65f141e011529febca06e
RUN apk add --no-cache samba-common-tools && pip install --no-cache-dir flask==3.1.3 gunicorn==25.1.0
WORKDIR /app
COPY app.py /app/app.py
COPY templates /app/templates
ENV HOME=/tmp LANG=C.UTF-8
USER 65534:65534
CMD ["gunicorn", "--no-control-socket", "--bind", "127.0.0.1:8137", "--workers", "2", "--timeout", "40", "app:app"]
