FROM python:3.14.5-bookworm
WORKDIR /usr/local/app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY code.py ./

EXPOSE 5001
CMD ["python", "code.py"]