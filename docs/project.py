Parent Class 
class Program: 
      def welcome(self): 
            print( "TEXT DOCUMENT ANALYZER") 
# Child Class  
class TextAnalyzer(Program): 
   def __init__(self, text): 
              self.text = text 
             self.words = text.lower().split() 

 def report(self): 
       print("Characters:", len(self.text)) 
       print("Words:", len(self.words)) 
       print("Unique Words:", len(set(self.words))) 
       count = {} 
      for word in self.words: 
            count[word] = count.get(word, 0) + 1 
          print("Top Words:") 
          for word, num in count.items(): 
                  print(word, ":", num) 
 def search(self, word): 
       print("Found:", self.words.count(word.lower())) 
text = input("Enter text: ") 
try: 
          analyzer = TextAnalyzer(text) 
         analyzer.welcome() 
         analyzer.report() 
        word = input("Search word: ") 
        analyzer.search(word) 
except: 
        print("Please enter valid text.")
