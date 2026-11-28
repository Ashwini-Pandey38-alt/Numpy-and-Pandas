import pandas as pd
import numpy as np
#Import 


def main():
    # A Series is like a labeled list of values.
    marks = pd.Series([85, 92, 78], name="Marks")
    print("Marks Series:")
    print(marks)

 # A DataFrame stores data in named columns, like a simple table.
    students = pd.DataFrame(
        {
            "Name": ["Asha", "Ravi", "Meera"],
            "Subject": ["Math", "Math", "Science"],
            "Marks": [85, 92, 78],
        }
    )

    print("\nStudent table:")
    print(students)



# Select a column and filter rows with a condition.
    print("\nNames:")
    print(students["Name"])

    high_scores = students[students["Marks"] >= 80]
    print("\nStudents with marks of 80 or more:")
    print(high_scores)


 # Add a new column, then calculate a summary.
    students["Passed"] = students["Marks"] >= 40
    print("\nAverage marks:", students["Marks"].mean())
    print("\nTable with Passed column:")
    print(students)
# basic no.2
import pandas as pd

data = {
    "Name": ["Asha", "Ravi", "Meera"],
    "Marks": [80, 90, 75]
}

students = pd.DataFrame(data)

print(students)

print("Names:")
print(students["Name"])

print("Students with marks above 80:")
print(students[students["Marks"] > 80])

print("Average marks:", students["Marks"].mean())


import pandas as pd

data = {
    "Item": ["Lunch", "Bus", "Notebook", "Coffee", "Dinner"],
    "Category": ["Food", "Travel", "Study", "Food", "Food"],
    "Amount": [120, 40, 80, 60, 180]
}

expenses = pd.DataFrame(data)

print("My expenses:")
print(expenses)

# Total and average expense
print("\nTotal spent:", expenses["Amount"].sum())
print("Average expense:", expenses["Amount"].mean())

# Show only food expenses
food_expenses = expenses[expenses["Category"] == "Food"]
print("\nFood expenses:")
print(food_expenses)

# Add up expenses in each category
print("\nTotal spent by category:")
print(expenses.groupby("Category")["Amount"].sum())

# Find the most expensive item
biggest_expense = expenses.loc[expenses["Amount"].idxmax()]
print("\nMost expensive item:")
print(biggest_expense)

import pandas as pd

books = pd.DataFrame({
    "Book": ["Python Basics", "Math Guide", "English Stories", "Science Book"],
    "Price": [300, 250, 180, 400],
    "Quantity": [4, 10, 3, 6]
})

# Calculate the total value of each book's stock
books["Stock Value"] = books["Price"] * books["Quantity"]

print("Book shop inventory:")
print(books)

print("\nTotal value of all stock:")
print(books["Stock Value"].sum())

# Find books with fewer than 5 copies
low_stock = books[books["Quantity"] < 5]
print("\nBooks with low stock:")
print(low_stock)

print("\nBooks sorted by quantity:")
print(books.sort_values("Quantity"))


mport pandas as pd

movies = pd.DataFrame({
    "Movie": ["Movie A", "Movie B", "Movie C", "Movie D"],
    "Genre": ["Action", "Comedy", "Action", "Comedy"],
    "Rating": [8.2, 7.5, 9.0, 6.8]
})

print("All movies:")
print(movies)

# Show movies with a rating of 8 or more
good_movies = movies[movies["Rating"] >= 8]
print("\nMovies rated 8 or more:")
print(good_movies)

# Find the average rating
print("\nAverage rating:", movies["Rating"].mean())



import pandas as pd

students = pd.DataFrame({
    "ID": [1, 2, 3],
    "Name": ["Asha", "Ravi", "Meera"]
})

marks = pd.DataFrame({
    "ID": [1, 2, 3],
    "Math": [85, 72, 90],
    "Science": [88, 80, 86]
})

# Join the tables using the ID column
result = pd.merge(students, marks, on="ID")

result["Total"] = result["Math"] + result["Science"]
result["Average"] = result["Total"] / 2

print(result)

top_student = result.loc[result["Average"].idxmax()]
print("\nHighest average:")
print(top_student["Name"], "-", top_student["Average"])


import pandas as pd

teams = pd.DataFrame({
    "Team": ["Lions", "Tigers", "Eagles", "Sharks"],
    "Wins": [3, 2, 2, 1],
    "Draws": [1, 2, 0, 1],
    "Losses": [0, 0, 2, 2]
})

teams["Matches"] = teams["Wins"] + teams["Draws"] + teams["Losses"]
teams["Points"] = teams["Wins"] * 3 + teams["Draws"]

# Put the team with the most points first
teams = teams.sort_values("Points", ascending=False)

print("Football points table:")
print(teams)


import pandas as pd

contacts = pd.DataFrame({
    "Name": [" asha ", "RAVI", "Meera ", "ASHA"],
    "City": ["delhi", "Mumbai", "Pune", "Delhi"]
})

print("Before cleaning:")
print(contacts)

# Remove extra spaces and make the text look consistent
contacts["Name"] = contacts["Name"].str.strip().str.title()
contacts["City"] = contacts["City"].str.strip().str.title()

# Remove duplicate rows
contacts = contacts.drop_duplicates()

print("\nAfter cleaning:")
print(contacts)



import pandas as pd

books = pd.DataFrame({
    "Book": ["Python Basics", "Math Guide", "Story Book"],
    "Total Pages": [200, 150, 120],
    "Pages Read": [80, 150, 60]
})

books["Progress"] = (
    books["Pages Read"] / books["Total Pages"] * 100
).round(1)

print("Reading progress:")
print(books)

print("\nAverage progress:", round(books["Progress"].mean(), 1), "%")

completed = books[books["Progress"] == 100]
print("\nCompleted books:")
print(completed["Book"])


import numpy as np

runners = np.array(["Asha", "Ravi", "Meera", "Kabir"])
times = np.array([14.2, 12.8, 13.5, 15.1])

# Get the order from fastest time to slowest time
order = np.argsort(times)

print("Race results:")
for position in range(len(order)):
    runner_index = order[position]
    print(position + 1, runners[runner_index], "-", times[runner_index], "seconds")

fastest_index = np.argmin(times)
print("\nFastest runner:", runners[fastest_index])

import pandas as pd

books = pd.DataFrame({
    "Book": ["Python Basics", "Math Guide", "English Stories", "Science Book"],
    "Price": [300, 250, 180, 400],
    "Quantity": [4, 10, 3, 6]
})

# Calculate the total value of each book's stock
books["Stock Value"] = books["Price"] * books["Quantity"]

print("Book shop inventory:")
print(books)

print("\nTotal value of all stock:")
print(books["Stock Value"].sum())

# Find books with fewer than 5 copies
low_stock = books[books["Quantity"] < 5]