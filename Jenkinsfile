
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
                bat '"C:\\Users\\LENOVO\\AppData\\Local\\Programs\\Python\\Python314\\python.exe" -m py_compile app.py'
            }
        }

        stage('Automated Testing') {
            steps {
                echo 'Running unit tests...'
                bat '"C:\\Users\\LENOVO\\AppData\\Local\\Programs\\Python\\Python314\\python.exe" -m unittest app -v'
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
