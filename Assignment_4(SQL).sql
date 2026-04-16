#1. Retrieve all information about movies directed by Christopher Nolan.
SELECT * 
FROM movie_rental_ltd.movie
WHERE Director = 'Christopher Nolan';

#2. Find all distinct genres in the Movies table.
SELECT DISTINCT Genre 
FROM movie_rental_ltd.movie;

#3. Display the top 5 highest-rated movies, sorted by their rating in descending order.
SELECT Title, Rating 
FROM movie_rental_ltd.movie
ORDER BY Rating DESC
LIMIT 5;

#4. List all movies released before the year 2000.
SELECT Title AS Movie, ReleaseYear 
FROM movie_rental_ltd.movie
WHERE ReleaseYear < 2000;

#5. Show the total number of movies in each genre.
SELECT Genre, COUNT(*) AS Total_movies
FROM movie_rental_ltd.movie
GROUP BY Genre;

#6. Find the total revenue of all movies in the Sci-Fi genre.
SELECT  SUM(BoxOfficeRevenue) AS Total_Revenue
FROM movie_rental_ltd.movie
WHERE Genre = 'Sci-Fi';

#7. Retrieve the titles of movies with a rating greater than 8.5 but less than 9.0.
SELECT Title, Rating
FROM movie_rental_ltd.movie
WHERE Rating > 8.5 AND Rating < 9.0;

#8. Display the names of all movies that have the word 'The' in their title.
SELECT Title
FROM movie_rental_ltd.movie
WHERE Title LIKE '%The%';

#9. Find the movie with the highest box office revenue.
SELECT Title, BoxOfficeRevenue AS Highest_Revenue
FROM movie_rental_ltd.movie
ORDER BY BoxOfficeRevenue DESC
LIMIT 1;

#10. Retrieve the average rating of all movies released after the year 2000.
SELECT ROUND(AVG(Rating), 2) AS AVG_RATING
FROM movie_rental_ltd.movie
WHERE ReleaseYear > 2000;
