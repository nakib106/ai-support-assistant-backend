# AI Support Assistant Backend

Production-style FastAPI backend for AI document Q&A with RAG, JWT authentication, PostgreSQL/pgvector, Redis caching, async processing, and monitoring.

## Overview

AI Support Assistant Backend is a production-style backend system for AI-powered document question answering and customer support.

This project demonstrates backend engineering for AI applications, including secure authentication, document ingestion, retrieval-augmented generation, vector search, caching, asynchronous processing, observability, and automated testing.

## Why this project?

Modern AI applications need more than calling an LLM API. They require reliable backend architecture, secure user access, efficient document retrieval, cost-aware caching, monitoring, and clean integration with multiple AI providers.

This project is designed to showcase those skills in a realistic backend system.

## Features

* JWT-based authentication and protected APIs
* Document upload and text extraction
* Text chunking and embedding generation
* Vector search using PostgreSQL and pgvector
* Retrieval-augmented generation for document Q&A
* Multi-provider LLM abstraction
* Redis caching for repeated queries
* Rate limiting for API protection
* Background document processing
* Structured logging and request tracing
* Prometheus-style metrics
* Docker Compose local development setup
* Automated tests with pytest
