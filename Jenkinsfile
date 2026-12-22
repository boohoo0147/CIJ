
pipeline {
    agent any

    stages {
        stage('Checkout Code') {
            steps {
                echo 'Checking out source code...'
                checkout scm
            }
        }

        stage('Build') {
            steps {
                echo 'Verifying Python application...'
                bat 'python -m py_compile app.py'
            }
        }

        stage('Automated Testing') {
            steps {
                echo 'Running unit tests...'
                bat 'python -m unittest app -v'
            }
        }
    }

    post {
        success {
            echo 'CI Pipeline completed successfully!'
        }
        failure {
            echo 'CI Pipeline failed!'
        }
    }
}
