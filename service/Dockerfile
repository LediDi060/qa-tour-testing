FROM alpine:3.20 AS artifact
RUN apk add --no-cache curl
RUN curl --fail --location --retry 4 --retry-delay 3 \
    https://raw.githubusercontent.com/netology-code/qa-diploma/master/aqa-shop.jar \
    --output /aqa-shop.jar \
 && echo "fac9bb76040482de7edb50aed98b57e823d88a1e316a974b0f4e49e6613e17eb  /aqa-shop.jar" | sha256sum -c -

FROM eclipse-temurin:11-jre
WORKDIR /app
COPY --from=artifact /aqa-shop.jar ./aqa-shop.jar
EXPOSE 8080
ENTRYPOINT ["java", "-jar", "aqa-shop.jar"]
