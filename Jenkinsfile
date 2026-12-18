pipeline {
    agent any
    options { timestamps(); disableConcurrentBuilds() }
    environment {
        AWS_DEFAULT_REGION = 'eu-north-1'
        ECR_REPOSITORY = 'REPLACE_WITH_ECR_REPOSITORY_URI'
        EKS_CLUSTER_NAME = 'retailmart-eks'
    }
    stages {
        stage('Checkout') {
            steps { checkout scm }
        }
        stage('Test') {
            steps {
                sh 'python3 -m venv .venv && . .venv/bin/activate && pip install -r app/requirements.txt pytest && PYTHONPATH=. pytest -q'
            }
        }
        stage('Build image') {
            steps { sh 'docker build -t retailmart:${BUILD_NUMBER} .' }
        }
        stage('Authenticate to ECR') {
            steps {
                sh 'aws ecr get-login-password --region $AWS_DEFAULT_REGION | docker login --username AWS --password-stdin $(aws sts get-caller-identity --query Account --output text).dkr.ecr.$AWS_DEFAULT_REGION.amazonaws.com'
            }
        }
        stage('Push image') {
            steps {
                sh 'docker tag retailmart:${BUILD_NUMBER} ${ECR_REPOSITORY}:${BUILD_NUMBER} && docker push ${ECR_REPOSITORY}:${BUILD_NUMBER}'
            }
        }
        stage('Deploy to EKS') {
            steps {
                sh 'aws eks update-kubeconfig --region $AWS_DEFAULT_REGION --name $EKS_CLUSTER_NAME && kubectl set image deployment/retailmart retailmart=${ECR_REPOSITORY}:${BUILD_NUMBER} -n retailmart && kubectl rollout status deployment/retailmart -n retailmart --timeout=180s'
            }
        }
    }
    post {
        success { echo 'RetailMart pipeline completed successfully.' }
        failure { echo 'Pipeline failed. Inspect the failed stage and console output.' }
        always { echo "Build ${BUILD_NUMBER} finished: ${currentBuild.currentResult}" }
    }
}
