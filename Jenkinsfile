pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                sh '''
                    python3 -m venv .venv
                    .venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Unit Tests') {
            steps {
                sh '.venv/bin/python -m unittest -v'
            }
        }

        stage('Docker Build') {
            steps {
                sh 'docker build -t jenkins-python-cicd:v1 .'
            }
        }

        stage('Deploy to Docker') {
            steps {
                sh '''
                    docker rm -f flask-cicd-app || true
                    docker run -d \
                        --name flask-cicd-app \
                        --restart unless-stopped \
                        -p 5000:5000 \
                        jenkins-python-cicd:v1
                '''
            }
        }
    }
}
