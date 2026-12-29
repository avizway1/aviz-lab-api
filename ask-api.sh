#!/bin/bash
# Waits for a healthy task of the service and asks the API. Example: ./ask-api.sh /api/info
C=aviz-lab-api
for try in $(seq 1 18); do
  TASKS=$(aws ecs list-tasks --cluster $C --service-name $C --query taskArns --output text)
  CARD=$(aws ecs describe-tasks --cluster $C --tasks $TASKS --output text \
    --query "tasks[?healthStatus=='HEALTHY'] | [0].attachments[0].details[?name=='networkInterfaceId'].value")
  [ -n "$CARD" ] && [ "$CARD" != "None" ] && break
  sleep 5
done
IP=$(aws ec2 describe-network-interfaces --network-interface-ids "$CARD" --output text \
  --query 'NetworkInterfaces[0].Association.PublicIp')
curl --silent --max-time 10 "http://$IP:5000$1"
