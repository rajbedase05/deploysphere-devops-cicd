
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                echo 'DeploySphere source code is ready'
            }
        }

        stage('Build') {
            steps {
                echo 'Building DeploySphere application'
            }
        }

        stage('Test') {
            steps {
                echo 'Testing DeploySphere application'
            }
        }
    }

    post {
        success {
            echo 'DeploySphere pipeline completed successfully!'
        }

        failure {
            echo 'DeploySphere pipeline failed!'
        }
    }
}
