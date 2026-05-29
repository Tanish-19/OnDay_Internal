pipeline {
    agent any // Runs on your local Mac or an enterprise server

    stages {
        stage('1. Checkout Code') {
            steps {
                echo 'Pulling latest code from GitHub...'
                checkout scm
            }
        }

        stage('2. Pull Heavy Model (DVC)') {
            steps {
                echo 'Pulling model.pkl via DVC...'
                // Assumes DVC is installed on the Jenkins worker
                sh 'dvc pull'
            }
        }

        stage('3. CI Test: Verify Model Training') {
            steps {
                echo 'Running train.py to ensure PyCaret still works...'
                // Uses your conda environment to test the training script
                sh '/opt/anaconda3/envs/mlops_env/bin/python train.py'
            }
        }

        stage('4. Deploy Application') {
            steps {
                echo 'Restarting BentoML Production Server...'
                // In a real environment, this would build a Docker container 
                // and push it to AWS/GCP.
                sh '/opt/anaconda3/envs/mlops_env/bin/bentoml serve service:DiabetesPredictor &'
            }
        }
    }
    
    post {
        success {
            echo 'SUCCESS: Pipeline completed. New model is live!'
        }
        failure {
            echo 'FAILED: Pipeline broke. Alerting the MLOps team.'
        }
    }
}