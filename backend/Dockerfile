FROM python:3.11-slim

WORKDIR /app

# Instalar ferramentas essenciais e limpar cache para economizar espaço
RUN apt-get update && apt-get install -y --no-install-recommends \
    nmap git wget curl unzip perl ruby libpango-1.0-0 libharfbuzz0b \
    libpangoft2-1.0-0 libpangocairo-1.0-0 \
    && rm -rf /var/lib/apt/lists/*

# Instalação simplificada de ferramentas (Nuclei, Subfinder)
RUN wget -q https://github.com/projectdiscovery/nuclei/releases/download/v3.1.8/nuclei_3.1.8_linux_amd64.zip \
    && unzip nuclei_3.1.8_linux_amd64.zip -d /usr/local/bin/ nuclei \
    && rm nuclei_3.1.8_linux_amd64.zip \
    && wget -q https://github.com/projectdiscovery/subfinder/releases/download/v2.6.6/subfinder_2.6.6_linux_amd64.zip \
    && unzip subfinder_2.6.6_linux_amd64.zip -d /usr/local/bin/ subfinder \
    && rm subfinder_2.6.6_linux_amd64.zip

# Nikto e WhatWeb Lightweight
RUN git clone --depth=1 https://github.com/sullo/nikto.git /opt/nikto \
    && ln -s /opt/nikto/program/nikto.pl /usr/local/bin/nikto \
    && git clone --depth=1 https://github.com/urbanadventurer/WhatWeb.git /opt/whatweb \
    && ln -s /opt/whatweb/whatweb /usr/local/bin/whatweb

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PYTHONPATH=/app
ENV PYTHONUNBUFFERED=1

EXPOSE 8000
