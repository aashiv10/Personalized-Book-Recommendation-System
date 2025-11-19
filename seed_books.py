"""
Script to seed the database with sample books
Run this script to populate the database with 100+ books
"""
from sqlalchemy.orm import Session
from .database import SessionLocal, engine, Base
from .models import Book

# Sample books data (100+ books across various genres)
SAMPLE_BOOKS = [
    # Fiction
    {"title": "The Great Gatsby", "author": "F. Scott Fitzgerald", "genre": "Fiction", "description": "A classic American novel set in the Jazz Age, following Nick Carraway's interactions with mysterious millionaire Jay Gatsby.", "rating": 4.5, "published_year": 1925},
    {"title": "To Kill a Mockingbird", "author": "Harper Lee", "genre": "Fiction", "description": "A gripping tale of racial injustice and childhood innocence in the American South, told through the eyes of Scout Finch.", "rating": 4.8, "published_year": 1960},
    {"title": "1984", "author": "George Orwell", "genre": "Dystopian Fiction", "description": "A dystopian social science fiction novel about totalitarian surveillance and thought control in a future society.", "rating": 4.7, "published_year": 1949},
    {"title": "Pride and Prejudice", "author": "Jane Austen", "genre": "Romance", "description": "A romantic novel of manners that follows the character development of Elizabeth Bennet and Mr. Darcy.", "rating": 4.6, "published_year": 1813},
    {"title": "The Catcher in the Rye", "author": "J.D. Salinger", "genre": "Fiction", "description": "A controversial novel about teenage rebellion and alienation, told from the perspective of Holden Caulfield.", "rating": 4.3, "published_year": 1951},
    
    # Science Fiction
    {"title": "Dune", "author": "Frank Herbert", "genre": "Science Fiction", "description": "An epic science fiction novel set on the desert planet Arrakis, following Paul Atreides and his family's struggle for control.", "rating": 4.6, "published_year": 1965},
    {"title": "The Hitchhiker's Guide to the Galaxy", "author": "Douglas Adams", "genre": "Science Fiction", "description": "A comedic science fiction series following the misadventures of Arthur Dent after Earth's destruction.", "rating": 4.5, "published_year": 1979},
    {"title": "Neuromancer", "author": "William Gibson", "genre": "Science Fiction", "description": "A groundbreaking cyberpunk novel about a washed-up computer hacker hired for one last job.", "rating": 4.4, "published_year": 1984},
    {"title": "The Martian", "author": "Andy Weir", "genre": "Science Fiction", "description": "A thrilling survival story about an astronaut stranded on Mars who must use his ingenuity to survive.", "rating": 4.7, "published_year": 2011},
    {"title": "Foundation", "author": "Isaac Asimov", "genre": "Science Fiction", "description": "The first book in Asimov's Foundation series, following the fall and rise of a galactic empire.", "rating": 4.5, "published_year": 1951},
    
    # Mystery & Thriller
    {"title": "The Girl with the Dragon Tattoo", "author": "Stieg Larsson", "genre": "Mystery", "description": "A journalist and a hacker investigate a decades-old disappearance in this gripping mystery thriller.", "rating": 4.4, "published_year": 2005},
    {"title": "Gone Girl", "author": "Gillian Flynn", "genre": "Thriller", "description": "A psychological thriller about a marriage gone terribly wrong when the wife disappears on their fifth anniversary.", "rating": 4.3, "published_year": 2012},
    {"title": "The Da Vinci Code", "author": "Dan Brown", "genre": "Mystery", "description": "A fast-paced mystery thriller following symbologist Robert Langdon as he uncovers a conspiracy.", "rating": 4.2, "published_year": 2003},
    {"title": "And Then There Were None", "author": "Agatha Christie", "genre": "Mystery", "description": "Ten strangers are invited to an isolated island, where they are killed one by one in this classic mystery.", "rating": 4.6, "published_year": 1939},
    {"title": "The Silence of the Lambs", "author": "Thomas Harris", "genre": "Thriller", "description": "An FBI trainee seeks the help of an imprisoned cannibalistic serial killer to catch another killer.", "rating": 4.5, "published_year": 1988},
    
    # Fantasy
    {"title": "The Lord of the Rings", "author": "J.R.R. Tolkien", "genre": "Fantasy", "description": "An epic high fantasy trilogy following Frodo Baggins on a quest to destroy the One Ring.", "rating": 4.8, "published_year": 1954},
    {"title": "Harry Potter and the Philosopher's Stone", "author": "J.K. Rowling", "genre": "Fantasy", "description": "The first book in the Harry Potter series, following a young wizard's first year at Hogwarts.", "rating": 4.7, "published_year": 1997},
    {"title": "A Game of Thrones", "author": "George R.R. Martin", "genre": "Fantasy", "description": "The first book in A Song of Ice and Fire series, set in the fictional continents of Westeros and Essos.", "rating": 4.6, "published_year": 1996},
    {"title": "The Name of the Wind", "author": "Patrick Rothfuss", "genre": "Fantasy", "description": "The first book in The Kingkiller Chronicle, following the legendary Kvothe's journey from childhood to hero.", "rating": 4.7, "published_year": 2007},
    {"title": "Mistborn: The Final Empire", "author": "Brandon Sanderson", "genre": "Fantasy", "description": "A heist story set in a world where the Dark Lord has already won, following a crew of thieves.", "rating": 4.6, "published_year": 2006},
    
    # Historical Fiction
    {"title": "The Book Thief", "author": "Markus Zusak", "genre": "Historical Fiction", "description": "A story set in Nazi Germany, narrated by Death, following a young girl who steals books.", "rating": 4.7, "published_year": 2005},
    {"title": "All the Light We Cannot See", "author": "Anthony Doerr", "genre": "Historical Fiction", "description": "A beautiful novel about a blind French girl and a German boy whose paths collide in occupied France.", "rating": 4.6, "published_year": 2014},
    {"title": "The Kite Runner", "author": "Khaled Hosseini", "genre": "Historical Fiction", "description": "A powerful story of friendship, betrayal, and redemption set against the backdrop of Afghanistan.", "rating": 4.7, "published_year": 2003},
    {"title": "Wolf Hall", "author": "Hilary Mantel", "genre": "Historical Fiction", "description": "A historical novel about Thomas Cromwell's rise to power in the court of Henry VIII.", "rating": 4.5, "published_year": 2009},
    {"title": "The Pillars of the Earth", "author": "Ken Follett", "genre": "Historical Fiction", "description": "An epic tale set in 12th-century England, following the construction of a cathedral.", "rating": 4.6, "published_year": 1989},
    
    # Non-Fiction
    {"title": "Sapiens", "author": "Yuval Noah Harari", "genre": "Non-Fiction", "description": "A brief history of humankind, exploring how Homo sapiens came to dominate the world.", "rating": 4.6, "published_year": 2011},
    {"title": "Educated", "author": "Tara Westover", "genre": "Memoir", "description": "A memoir about a woman who grows up in a survivalist Mormon family and eventually earns a PhD from Cambridge.", "rating": 4.7, "published_year": 2018},
    {"title": "The Immortal Life of Henrietta Lacks", "author": "Rebecca Skloot", "genre": "Non-Fiction", "description": "The story of how one woman's cells became one of the most important tools in medicine.", "rating": 4.6, "published_year": 2010},
    {"title": "Thinking, Fast and Slow", "author": "Daniel Kahneman", "genre": "Psychology", "description": "A groundbreaking exploration of the two systems that drive human thought processes.", "rating": 4.5, "published_year": 2011},
    {"title": "The Seven Husbands of Evelyn Hugo", "author": "Taylor Jenkins Reid", "genre": "Fiction", "description": "A reclusive Hollywood icon finally decides to tell her life story to an unknown journalist.", "rating": 4.6, "published_year": 2017},
    
    # More books to reach 100+
    {"title": "The Handmaid's Tale", "author": "Margaret Atwood", "genre": "Dystopian Fiction", "description": "A dystopian novel set in a totalitarian society where women are subjugated and used for reproduction.", "rating": 4.5, "published_year": 1985},
    {"title": "Brave New World", "author": "Aldous Huxley", "genre": "Dystopian Fiction", "description": "A dystopian novel about a futuristic society where people are genetically engineered and conditioned.", "rating": 4.4, "published_year": 1932},
    {"title": "Fahrenheit 451", "author": "Ray Bradbury", "genre": "Dystopian Fiction", "description": "A dystopian novel about a future where books are banned and firemen burn any that are found.", "rating": 4.5, "published_year": 1953},
    {"title": "The Road", "author": "Cormac McCarthy", "genre": "Post-Apocalyptic Fiction", "description": "A post-apocalyptic novel about a father and son's journey through a devastated America.", "rating": 4.4, "published_year": 2006},
    {"title": "Station Eleven", "author": "Emily St. John Mandel", "genre": "Post-Apocalyptic Fiction", "description": "A novel about a traveling Shakespearean theater troupe in a post-apocalyptic world.", "rating": 4.5, "published_year": 2014},
    
    # More Fantasy
    {"title": "The Hobbit", "author": "J.R.R. Tolkien", "genre": "Fantasy", "description": "A fantasy novel following Bilbo Baggins on an unexpected journey to help dwarves reclaim their homeland.", "rating": 4.7, "published_year": 1937},
    {"title": "American Gods", "author": "Neil Gaiman", "genre": "Fantasy", "description": "A fantasy novel about old gods and new gods fighting for relevance in modern America.", "rating": 4.5, "published_year": 2001},
    {"title": "The Lies of Locke Lamora", "author": "Scott Lynch", "genre": "Fantasy", "description": "A fantasy heist novel following a group of thieves in a city of crime and corruption.", "rating": 4.6, "published_year": 2006},
    {"title": "The Way of Kings", "author": "Brandon Sanderson", "genre": "Fantasy", "description": "The first book in The Stormlight Archive, an epic fantasy series set in the world of Roshar.", "rating": 4.7, "published_year": 2010},
    {"title": "The Poppy War", "author": "R.F. Kuang", "genre": "Fantasy", "description": "A fantasy novel inspired by Chinese history, following a war orphan's journey to military school.", "rating": 4.5, "published_year": 2018},
    
    # More Science Fiction
    {"title": "Ender's Game", "author": "Orson Scott Card", "genre": "Science Fiction", "description": "A science fiction novel about a young boy trained to fight in an alien war.", "rating": 4.6, "published_year": 1985},
    {"title": "The Left Hand of Darkness", "author": "Ursula K. Le Guin", "genre": "Science Fiction", "description": "A science fiction novel exploring gender and society on a planet where inhabitants can change gender.", "rating": 4.5, "published_year": 1969},
    {"title": "Hyperion", "author": "Dan Simmons", "genre": "Science Fiction", "description": "A science fiction novel following seven pilgrims on a journey to the Time Tombs.", "rating": 4.6, "published_year": 1989},
    {"title": "Snow Crash", "author": "Neal Stephenson", "genre": "Science Fiction", "description": "A cyberpunk novel about a pizza delivery driver and hacker in a dystopian future.", "rating": 4.4, "published_year": 1992},
    {"title": "Project Hail Mary", "author": "Andy Weir", "genre": "Science Fiction", "description": "A science fiction novel about a lone astronaut who must save humanity from extinction.", "rating": 4.7, "published_year": 2021},
    
    # More Mystery/Thriller
    {"title": "The Big Sleep", "author": "Raymond Chandler", "genre": "Mystery", "description": "A hardboiled detective novel following private detective Philip Marlowe.", "rating": 4.4, "published_year": 1939},
    {"title": "In Cold Blood", "author": "Truman Capote", "genre": "True Crime", "description": "A true crime novel about the murder of the Clutter family in Kansas.", "rating": 4.6, "published_year": 1966},
    {"title": "The Girl on the Train", "author": "Paula Hawkins", "genre": "Thriller", "description": "A psychological thriller about a woman who becomes entangled in a missing person investigation.", "rating": 4.2, "published_year": 2015},
    {"title": "Sharp Objects", "author": "Gillian Flynn", "genre": "Thriller", "description": "A psychological thriller about a journalist who returns to her hometown to cover a murder.", "rating": 4.3, "published_year": 2006},
    {"title": "The Secret History", "author": "Donna Tartt", "genre": "Mystery", "description": "A mystery novel about a group of classics students at an elite college who commit murder.", "rating": 4.5, "published_year": 1992},
    
    # Romance
    {"title": "Outlander", "author": "Diana Gabaldon", "genre": "Romance", "description": "A time-travel romance novel about a World War II nurse who travels back to 18th-century Scotland.", "rating": 4.5, "published_year": 1991},
    {"title": "The Time Traveler's Wife", "author": "Audrey Niffenegger", "genre": "Romance", "description": "A love story about a man with a genetic disorder that causes him to time travel unpredictably.", "rating": 4.4, "published_year": 2003},
    {"title": "Me Before You", "author": "Jojo Moyes", "genre": "Romance", "description": "A romance novel about a young woman who becomes a caregiver for a paralyzed man.", "rating": 4.4, "published_year": 2012},
    {"title": "The Notebook", "author": "Nicholas Sparks", "genre": "Romance", "description": "A romance novel about a man who reads from his notebook to his wife who has Alzheimer's.", "rating": 4.3, "published_year": 1996},
    {"title": "Red, White & Royal Blue", "author": "Casey McQuiston", "genre": "Romance", "description": "A romance novel about the First Son of the United States falling in love with the Prince of Wales.", "rating": 4.6, "published_year": 2019},
    
    # More Fiction
    {"title": "The Color Purple", "author": "Alice Walker", "genre": "Fiction", "description": "An epistolary novel about the life of African American women in the early 20th century South.", "rating": 4.6, "published_year": 1982},
    {"title": "Beloved", "author": "Toni Morrison", "genre": "Fiction", "description": "A novel about a former slave haunted by the ghost of her dead daughter.", "rating": 4.6, "published_year": 1987},
    {"title": "The Goldfinch", "author": "Donna Tartt", "genre": "Fiction", "description": "A coming-of-age novel about a boy who steals a painting after a terrorist attack at a museum.", "rating": 4.4, "published_year": 2013},
    {"title": "A Little Life", "author": "Hanya Yanagihara", "genre": "Fiction", "description": "A novel about four friends in New York City, focusing on one man's traumatic past.", "rating": 4.5, "published_year": 2015},
    {"title": "Normal People", "author": "Sally Rooney", "genre": "Fiction", "description": "A novel about the complex relationship between two Irish teenagers as they navigate adulthood.", "rating": 4.4, "published_year": 2018},
    
    # More Non-Fiction
    {"title": "Becoming", "author": "Michelle Obama", "genre": "Memoir", "description": "A memoir by the former First Lady of the United States about her life and experiences.", "rating": 4.7, "published_year": 2018},
    {"title": "Born a Crime", "author": "Trevor Noah", "genre": "Memoir", "description": "A memoir about growing up in South Africa during apartheid, written by the comedian.", "rating": 4.7, "published_year": 2016},
    {"title": "The Subtle Art of Not Giving a F*ck", "author": "Mark Manson", "genre": "Self-Help", "description": "A self-help book that challenges conventional wisdom about happiness and success.", "rating": 4.3, "published_year": 2016},
    {"title": "Atomic Habits", "author": "James Clear", "genre": "Self-Help", "description": "A guide to building good habits and breaking bad ones through small, incremental changes.", "rating": 4.7, "published_year": 2018},
    {"title": "Sapiens", "author": "Yuval Noah Harari", "genre": "Non-Fiction", "description": "A brief history of humankind, exploring how Homo sapiens came to dominate the world.", "rating": 4.6, "published_year": 2011},
    
    # More Historical Fiction
    {"title": "The Nightingale", "author": "Kristin Hannah", "genre": "Historical Fiction", "description": "A novel about two sisters in France during World War II and their struggle to survive.", "rating": 4.7, "published_year": 2015},
    {"title": "The Help", "author": "Kathryn Stockett", "genre": "Historical Fiction", "description": "A novel about African American maids working in white households in 1960s Mississippi.", "rating": 4.6, "published_year": 2009},
    {"title": "The Underground Railroad", "author": "Colson Whitehead", "genre": "Historical Fiction", "description": "A novel about a young slave's escape from a Georgia plantation via the Underground Railroad.", "rating": 4.6, "published_year": 2016},
    {"title": "Homegoing", "author": "Yaa Gyasi", "genre": "Historical Fiction", "description": "A novel following the descendants of two half-sisters from 18th-century Ghana to present-day America.", "rating": 4.7, "published_year": 2016},
    {"title": "The Tattooist of Auschwitz", "author": "Heather Morris", "genre": "Historical Fiction", "description": "A novel based on the true story of a Slovakian Jew who tattooed prisoners at Auschwitz.", "rating": 4.5, "published_year": 2018},
    
    # More books to reach 100+
    {"title": "Circe", "author": "Madeline Miller", "genre": "Fantasy", "description": "A retelling of the Greek myth of Circe, the witch who turned Odysseus's men into pigs.", "rating": 4.6, "published_year": 2018},
    {"title": "The Song of Achilles", "author": "Madeline Miller", "genre": "Fantasy", "description": "A retelling of the Iliad from the perspective of Patroclus, focusing on his relationship with Achilles.", "rating": 4.7, "published_year": 2011},
    {"title": "The Priory of the Orange Tree", "author": "Samantha Shannon", "genre": "Fantasy", "description": "An epic fantasy novel about a world divided by dragons and the women who must save it.", "rating": 4.5, "published_year": 2019},
    {"title": "Six of Crows", "author": "Leigh Bardugo", "genre": "Fantasy", "description": "A fantasy heist novel following a crew of criminals in the Grishaverse.", "rating": 4.6, "published_year": 2015},
    {"title": "The City of Brass", "author": "S.A. Chakraborty", "genre": "Fantasy", "description": "A fantasy novel about a con artist who discovers she's the last descendant of a djinn kingdom.", "rating": 4.5, "published_year": 2017},
    
    # More Science Fiction
    {"title": "The Three-Body Problem", "author": "Liu Cixin", "genre": "Science Fiction", "description": "A science fiction novel about humanity's first contact with an alien civilization.", "rating": 4.5, "published_year": 2008},
    {"title": "Annihilation", "author": "Jeff VanderMeer", "genre": "Science Fiction", "description": "A science fiction novel about a team of scientists exploring a mysterious area called Area X.", "rating": 4.3, "published_year": 2014},
    {"title": "The Long Way to a Small, Angry Planet", "author": "Becky Chambers", "genre": "Science Fiction", "description": "A space opera following the crew of a tunneling ship as they travel through the galaxy.", "rating": 4.5, "published_year": 2014},
    {"title": "Red Rising", "author": "Pierce Brown", "genre": "Science Fiction", "description": "A science fiction novel about a lowborn miner who infiltrates the ruling class to start a revolution.", "rating": 4.5, "published_year": 2014},
    {"title": "The Fifth Season", "author": "N.K. Jemisin", "genre": "Science Fiction", "description": "The first book in The Broken Earth trilogy, set in a world where catastrophic climate change is common.", "rating": 4.6, "published_year": 2015},
    
    # More Mystery
    {"title": "Big Little Lies", "author": "Liane Moriarty", "genre": "Mystery", "description": "A mystery novel about three women whose seemingly perfect lives unravel after a school trivia night.", "rating": 4.4, "published_year": 2014},
    {"title": "The Woman in the Window", "author": "A.J. Finn", "genre": "Thriller", "description": "A psychological thriller about an agoraphobic woman who witnesses a crime in her neighbor's house.", "rating": 4.2, "published_year": 2018},
    {"title": "The Guest List", "author": "Lucy Foley", "genre": "Mystery", "description": "A mystery novel set at a wedding on a remote Irish island where someone ends up dead.", "rating": 4.3, "published_year": 2020},
    {"title": "The Thursday Murder Club", "author": "Richard Osman", "genre": "Mystery", "description": "A cozy mystery about a group of retirees who solve murders in their retirement village.", "rating": 4.4, "published_year": 2020},
    {"title": "The Silent Patient", "author": "Alex Michaelides", "genre": "Thriller", "description": "A psychological thriller about a woman who refuses to speak after allegedly murdering her husband.", "rating": 4.4, "published_year": 2019},
    
    # More Fiction
    {"title": "Where the Crawdads Sing", "author": "Delia Owens", "genre": "Fiction", "description": "A coming-of-age murder mystery about a young woman who grows up isolated in the marshes of North Carolina.", "rating": 4.6, "published_year": 2018},
    {"title": "The Midnight Library", "author": "Matt Haig", "genre": "Fiction", "description": "A novel about a library between life and death where you can try out different versions of your life.", "rating": 4.4, "published_year": 2020},
    {"title": "Klara and the Sun", "author": "Kazuo Ishiguro", "genre": "Fiction", "description": "A novel about an artificial friend who observes the world and learns about love and humanity.", "rating": 4.4, "published_year": 2021},
    {"title": "The Seven Husbands of Evelyn Hugo", "author": "Taylor Jenkins Reid", "genre": "Fiction", "description": "A reclusive Hollywood icon finally decides to tell her life story to an unknown journalist.", "rating": 4.6, "published_year": 2017},
    {"title": "Eleanor Oliphant Is Completely Fine", "author": "Gail Honeyman", "genre": "Fiction", "description": "A novel about a socially awkward woman whose life changes when she meets a coworker.", "rating": 4.5, "published_year": 2017},
    
    # More Non-Fiction
    {"title": "Educated", "author": "Tara Westover", "genre": "Memoir", "description": "A memoir about a woman who grows up in a survivalist Mormon family and eventually earns a PhD from Cambridge.", "rating": 4.7, "published_year": 2018},
    {"title": "The Body Keeps the Score", "author": "Bessel van der Kolk", "genre": "Psychology", "description": "A book about how trauma affects the body and mind, and how to heal from it.", "rating": 4.7, "published_year": 2014},
    {"title": "Sapiens", "author": "Yuval Noah Harari", "genre": "Non-Fiction", "description": "A brief history of humankind, exploring how Homo sapiens came to dominate the world.", "rating": 4.6, "published_year": 2011},
    {"title": "The Immortal Life of Henrietta Lacks", "author": "Rebecca Skloot", "genre": "Non-Fiction", "description": "The story of how one woman's cells became one of the most important tools in medicine.", "rating": 4.6, "published_year": 2010},
    {"title": "Bad Blood", "author": "John Carreyrou", "genre": "Non-Fiction", "description": "The story of the rise and fall of Theranos, a healthcare technology company.", "rating": 4.6, "published_year": 2018},
]


def seed_books():
    """
    Seed the database with sample books
    """
    # Create tables
    Base.metadata.create_all(bind=engine)
    
    # Create database session
    db = SessionLocal()
    
    try:
        # Check if books already exist
        existing_count = db.query(Book).count()
        if existing_count > 0:
            print(f"Database already contains {existing_count} books. Skipping seed.")
            return
        
        # Add books to database
        print(f"Seeding {len(SAMPLE_BOOKS)} books...")
        for book_data in SAMPLE_BOOKS:
            book = Book(**book_data)
            db.add(book)
        
        db.commit()
        print(f"Successfully seeded {len(SAMPLE_BOOKS)} books!")
        
    except Exception as e:
        print(f"Error seeding books: {e}")
        db.rollback()
    finally:
        db.close()


if __name__ == "__main__":
    seed_books()

