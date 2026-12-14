pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main', url: 'https://github.com/i10-bm/ml-project.git'
            }
        }

        stage('Create Python Environment') {
            steps {
                sh 'python3 -m venv .dk'
            }
        }

        stage('Install Requirements') {
            steps {
                sh '''
                    . .dk/bin/activate
                    pip install --upgrade pip
                    pip install -r Docker/requirements.txt
                '''
            }
        }

        stage('Test Application') {
            steps {
                sh '''
                    . .dk/bin/activate
                    python3 -m py_compile Docker/app.py
                    python3 -c "import Docker.app"
                '''
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t docker-flask-app:latest -f Docker/Dockerfile Docker/'
            }
        }
    }
}
