# Stage 1 — build the JAR with Maven
FROM maven:3.9.4-eclipse-temurin-17 AS build
WORKDIR /app
COPY pom.xml .
COPY src ./src
RUN mvn -B -DskipTests clean package

# Stage 2 — serve with nginx
FROM nginx:stable-alpine
# Copy built jar and index.html into nginx www root
COPY --from=build /app/target/*.jar /usr/share/nginx/html/
COPY index.html /usr/share/nginx/html/
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
