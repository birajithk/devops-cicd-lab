FROM python:3.12-slim

WORKDIR /app

COPY app.py web.py /app/

EXPOSE 8080

CMD [ "python", "web.pycalculator-web" ]