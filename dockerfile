FROM python:3.10-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_ROOT_USER_ACTION=ignore

WORKDIR /app

RUN useradd --create-home appuser && chown appuser:appuser /app

COPY requirements.txt setup.py ./

RUN pip install --upgrade pip && \
    pip install torch==2.14.1 torchvision==0.29.2 --index-url https://download.pytorch.org/whl/cpu && \
    pip install -r requirements.txt

COPY --chown=appuser:appuser . .

USER appuser

EXPOSE 8000

CMD ["python", "app.py"]
