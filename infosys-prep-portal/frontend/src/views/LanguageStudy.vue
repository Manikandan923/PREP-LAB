<template>
  <section class="learn-portal" :style="{ '--language-accent': activeLanguage.accent, '--language-soft': activeLanguage.soft }">
    <header class="learn-heading">
      <div>
        <p class="eyebrow">LANGUAGE STUDY</p>
        <h1>Learn the language. Then use it.</h1>
        <p>Build from first principles with guided walkthroughs, worked examples, and practice across six core languages.</p>
      </div>
      <div class="language-count"><strong>06</strong><span>learning tracks</span></div>
    </header>

    <nav class="language-picker" aria-label="Choose a programming language">
      <button
        v-for="language in languages"
        :key="language.id"
        type="button"
        :class="['language-option', { selected: language.id === selectedLanguage }]"
        :aria-pressed="language.id === selectedLanguage"
        @click="chooseLanguage(language.id)"
      >
        <span class="language-symbol">{{ language.symbol }}</span>
        <span>{{ language.name }}</span>
      </button>
    </nav>

    <section class="track-intro">
      <div class="track-mark" aria-hidden="true">{{ activeLanguage.symbol }}</div>
      <div class="track-copy">
        <p class="eyebrow">{{ activeLanguage.level }} TRACK</p>
        <h2>{{ activeLanguage.name }}</h2>
        <p>{{ activeLanguage.overview }}</p>
      </div>
      <div class="track-counts">
        <span><strong>{{ currentModules.length }}</strong> modules</span>
        <span><strong>{{ exerciseCount }}</strong> practice prompts</span>
      </div>
    </section>

    <div class="study-toolbar">
      <div class="mode-switch" role="tablist" aria-label="Study mode">
        <button type="button" role="tab" :aria-selected="mode === 'learn'" :class="{ active: mode === 'learn' }" @click="mode = 'learn'">Learn</button>
        <button type="button" role="tab" :aria-selected="mode === 'practice'" :class="{ active: mode === 'practice' }" @click="mode = 'practice'">Practice</button>
      </div>
      <span class="mode-caption">{{ mode === 'learn' ? 'Concepts with worked examples' : 'Try each prompt before revealing the solution' }}</span>
    </div>

    <div v-if="mode === 'learn'" class="lesson-layout">
      <nav class="lesson-nav" aria-label="Learning modules">
        <h3>Learning path</h3>
        <button
          v-for="(module, index) in currentModules"
          :key="module.title"
          type="button"
          :class="['lesson-link', { selected: index === selectedModule }]"
          :aria-current="index === selectedModule ? 'step' : undefined"
          @click="selectedModule = index"
        >
          <span class="lesson-index">{{ String(index + 1).padStart(2, '0') }}</span>
          <span class="lesson-link-copy"><span>{{ module.title }}</span><small>{{ module.stage }}</small></span>
        </button>
      </nav>

      <article class="lesson-panel">
        <div class="lesson-heading">
          <div>
            <p class="eyebrow">{{ currentModule.stage.toUpperCase() }} · MODULE {{ String(selectedModule + 1).padStart(2, '0') }} / {{ String(currentModules.length).padStart(2, '0') }}</p>
            <h3>{{ currentModule.title }}</h3>
          </div>
          <button class="copy-code" type="button" @click="copyCode">{{ copied ? 'Copied' : 'Copy example' }}</button>
        </div>
        <p class="lesson-summary">{{ currentModule.summary }}</p>
        <div class="code-window">
          <div class="code-window-bar"><span>{{ activeLanguage.name }} example</span><span class="code-dot" aria-hidden="true"></span></div>
          <pre><code>{{ currentModule.code }}</code></pre>
        </div>
        <section class="explanation-block" aria-label="Detailed lesson explanation">
          <div class="concept-note">
            <p class="explanation-label">THE CONCEPT</p>
            <p>{{ currentDetails.concept }}</p>
          </div>
          <div v-if="currentDetails.sections?.length" class="topic-breakdown">
            <p class="explanation-label">CORE IDEAS IN THIS TOPIC</p>
            <article v-for="section in currentDetails.sections" :key="section.title" class="topic-breakdown-item">
              <h4>{{ section.title }}</h4>
              <p>{{ section.explanation }}</p>
            </article>
          </div>
          <div class="walkthrough-note">
            <p class="explanation-label">WALK THROUGH IT</p>
            <ol>
              <li v-for="(step, index) in currentDetails.steps" :key="index">{{ step }}</li>
            </ol>
          </div>
          <div class="explanation-bottom">
            <div class="result-note">
              <p class="explanation-label">EXPECTED RESULT</p>
              <p>{{ currentDetails.result }}</p>
            </div>
            <div class="pitfall-note">
              <p class="explanation-label">WATCH OUT</p>
              <p>{{ currentDetails.pitfall }}</p>
            </div>
          </div>
          <details class="understanding-check">
            <summary>Check your understanding: {{ currentDetails.question }}</summary>
            <p>{{ currentDetails.answer }}</p>
          </details>
        </section>
        <div class="lesson-footer">
          <span>{{ currentModule.exercises.length }} related practice prompts</span>
          <button type="button" @click="mode = 'practice'">Practice this language <span aria-hidden="true">→</span></button>
        </div>
      </article>
    </div>

    <section v-else class="practice-panel">
      <div class="practice-heading">
        <div>
          <p class="eyebrow">{{ activeLanguage.name.toUpperCase() }} EXERCISES</p>
          <h3>Practice the fundamentals</h3>
          <p>Work it out first, then open a solution to compare approaches.</p>
        </div>
        <label class="exercise-search">
          <span class="sr-only">Filter practice prompts</span>
          <input v-model="practiceSearch" type="search" placeholder="Filter questions" />
        </label>
      </div>
      <p v-if="filteredExercises.length === 0" class="empty-exercises">No prompts match that search.</p>
      <article v-for="(exercise, index) in filteredExercises" :key="exercise.id" class="exercise-row">
        <span class="exercise-number">{{ String(index + 1).padStart(2, '0') }}</span>
        <div class="exercise-content">
          <span class="exercise-topic">{{ exercise.module }}</span>
          <h4>{{ exercise.prompt }}</h4>
          <details>
            <summary>Show example solution</summary>
            <pre><code>{{ exercise.answer }}</code></pre>
          </details>
        </div>
      </article>
    </section>
  </section>
</template>

<script setup>
import { computed, ref, watch } from 'vue'
import { getLanguagePathway } from '../data/languagePathways'

const languages = [
  {
    id: 'python', name: 'Python', symbol: 'Py', level: 'Beginner to advanced', accent: '#278c75', soft: '#e8f5ef',
    overview: 'A readable, general-purpose language. Follow the document’s progression from variables and operators through functions, collections, object-oriented programming, files, and interview problems.',
    modules: [
      { title: 'Syntax & data types', summary: 'Python uses indentation to group code. Variables take their type from the value assigned, and built-in collections help model everyday data.', code: 'name = "Asha"\nmarks = [76, 91, 84]\naverage = sum(marks) / len(marks)\n\nprint(f"{name}: {average:.1f}")', takeaway: 'Use meaningful names and let indentation define each block. Convert input explicitly when you need a number.', exercises: [{ prompt: 'Given marks [68, 82, 95], calculate and print their average.', answer: 'marks = [68, 82, 95]\naverage = sum(marks) / len(marks)\nprint(average)' }, { prompt: 'Convert the string "42" to an integer, add 8, and print the result.', answer: 'value = int("42")\nprint(value + 8)' }] },
      { title: 'Conditions & loops', summary: 'Use if, elif, and else to branch. for and while loops repeat work; range() is commonly used for a fixed number of iterations.', code: 'for number in range(1, 8):\n    if number % 2 == 0:\n        print(number, "is even")\n    else:\n        print(number, "is odd")', takeaway: 'Check the loop boundary and the order of conditions. A remainder check with % is a simple way to classify integers.', exercises: [{ prompt: 'Print the even numbers from 2 through 20.', answer: 'for number in range(2, 21, 2):\n    print(number)' }, { prompt: 'Given a year, print whether it is a leap year.', answer: 'year = 2024\nif year % 400 == 0 or (year % 4 == 0 and year % 100 != 0):\n    print("Leap year")\nelse:\n    print("Not a leap year")' }] },
      { title: 'Functions & collections', summary: 'Functions package reusable behavior. Lists preserve order, dictionaries map keys to values, and comprehensions express simple transformations clearly.', code: 'def word_counts(text):\n    counts = {}\n    for word in text.lower().split():\n        counts[word] = counts.get(word, 0) + 1\n    return counts\n\nprint(word_counts("code well code often"))', takeaway: 'Keep functions focused: accept inputs, compute a result, and return it. Choose a collection based on how you need to access its data.', exercises: [{ prompt: 'Write a function that returns the largest value in a list without using max().', answer: 'def largest(values):\n    result = values[0]\n    for value in values[1:]:\n        if value > result:\n            result = value\n    return result' }, { prompt: 'Count the vowels in a word.', answer: 'word = "language"\nvowels = sum(1 for letter in word.lower() if letter in "aeiou")\nprint(vowels)' }] },
      { title: 'Classes, errors & files', summary: 'Classes combine data and behavior. Exceptions let a program handle invalid input, while with open(...) safely manages files.', code: 'class BankAccount:\n    def __init__(self, owner, balance=0):\n        self.owner = owner\n        self.balance = balance\n\n    def deposit(self, amount):\n        if amount <= 0:\n            raise ValueError("Amount must be positive")\n        self.balance += amount\n\naccount = BankAccount("Mira")\naccount.deposit(50)', takeaway: 'Protect object state with methods and validate input at the boundary. Use context managers for files so they close reliably.', exercises: [{ prompt: 'Create a Rectangle class with width and height and an area() method.', answer: 'class Rectangle:\n    def __init__(self, width, height):\n        self.width = width\n        self.height = height\n\n    def area(self):\n        return self.width * self.height' }, { prompt: 'Read a number from a file and handle a missing or invalid value.', answer: 'try:\n    with open("number.txt", encoding="utf-8") as file:\n        value = int(file.read())\nexcept (OSError, ValueError):\n    print("Could not read a valid number")' }] },
    ],
  },
  {
    id: 'java', name: 'Java', symbol: 'Jv', level: 'Beginner to advanced', accent: '#d46b36', soft: '#fff0e7',
    overview: 'A statically typed, object-oriented language. Learn types and control flow first, then methods, collections, classes, and exception handling.',
    modules: [
      { title: 'Types & program entry', summary: 'Java declares a type for each variable. Execution begins in the main method of a class.', code: 'public class Main {\n    public static void main(String[] args) {\n        String name = "Asha";\n        int[] marks = {76, 91, 84};\n        int total = 0;\n        for (int mark : marks) total += mark;\n        System.out.println(name + ": " + total / marks.length);\n    }\n}', takeaway: 'Choose a type that matches the data and keep the class name aligned with the file name for public classes.', exercises: [{ prompt: 'Store three test scores in an int array and print their total.', answer: 'int[] scores = {70, 85, 90};\nint total = 0;\nfor (int score : scores) total += score;\nSystem.out.println(total);' }, { prompt: 'Convert the text "37" to an integer and add 5.', answer: 'int value = Integer.parseInt("37");\nSystem.out.println(value + 5);' }] },
      { title: 'Conditions & iteration', summary: 'Boolean expressions control if/else branches. for and while loops are useful for counted and condition-driven repetition.', code: 'int score = 82;\nif (score >= 90) {\n    System.out.println("A");\n} else if (score >= 75) {\n    System.out.println("B");\n} else {\n    System.out.println("Keep practicing");\n}', takeaway: 'Use braces even for short blocks. It makes control flow easier to read and safer to extend.', exercises: [{ prompt: 'Print the numbers from 1 to 10 with a for loop.', answer: 'for (int number = 1; number <= 10; number++) {\n    System.out.println(number);\n}' }, { prompt: 'Check whether an integer is divisible by both 3 and 5.', answer: 'if (number % 3 == 0 && number % 5 == 0) {\n    System.out.println("Divisible by both");\n}' }] },
      { title: 'Methods & collections', summary: 'Methods give a name to reusable work. ArrayList grows as items are added, unlike a fixed-size array.', code: 'import java.util.ArrayList;\n\nstatic double average(ArrayList<Integer> values) {\n    int total = 0;\n    for (int value : values) total += value;\n    return (double) total / values.size();\n}\n\nArrayList<Integer> scores = new ArrayList<>();\nscores.add(80);\nscores.add(90);', takeaway: 'Define clear parameter and return types. Use a collection that matches whether the size is fixed or changes.', exercises: [{ prompt: 'Write a method that returns the square of an integer.', answer: 'static int square(int value) {\n    return value * value;\n}' }, { prompt: 'Find the largest value in an ArrayList<Integer>.', answer: 'int largest = values.get(0);\nfor (int value : values) {\n    if (value > largest) largest = value;\n}' }] },
      { title: 'Objects & exceptions', summary: 'A class defines fields and methods; a constructor initializes each object. try/catch handles exceptional situations.', code: 'class Product {\n    String name;\n    double price;\n\n    Product(String name, double price) {\n        this.name = name;\n        this.price = price;\n    }\n}\n\ntry {\n    int quantity = Integer.parseInt("3");\n} catch (NumberFormatException error) {\n    System.out.println("Enter a whole number");\n}', takeaway: 'Keep fields private when they need validation, and catch the specific exception you can meaningfully handle.', exercises: [{ prompt: 'Create a Student class with a name field and a constructor.', answer: 'class Student {\n    private String name;\n\n    Student(String name) {\n        this.name = name;\n    }\n}' }, { prompt: 'Parse text as a number and print a friendly message for invalid input.', answer: 'try {\n    int value = Integer.parseInt(text);\n} catch (NumberFormatException error) {\n    System.out.println("Invalid number");\n}' }] },
    ],
  },
  {
    id: 'c', name: 'C', symbol: 'C', level: 'Beginner to intermediate', accent: '#3771a8', soft: '#eaf2fb',
    overview: 'A procedural language close to the machine. Build confidence with types, functions, arrays, pointers, and explicit memory management.',
    modules: [
      { title: 'Types & input/output', summary: 'C variables have declared types. printf formats output, while scanf reads input through a pointer to the destination.', code: '#include <stdio.h>\n\nint main(void) {\n    char name[32] = "Asha";\n    int score = 87;\n    printf("%s scored %d\\n", name, score);\n    return 0;\n}', takeaway: 'Match each format specifier to its type, and check input operations before relying on their values.', exercises: [{ prompt: 'Declare two integers and print their sum.', answer: 'int left = 12;\nint right = 8;\nprintf("%d\\n", left + right);' }, { prompt: 'Read one integer and print whether it is even.', answer: 'int value;\nif (scanf("%d", &value) == 1) {\n    puts(value % 2 == 0 ? "Even" : "Odd");\n}' }] },
      { title: 'Branches & loops', summary: 'if/else selects a path. for and while repeat statements; each loop needs a clear stopping condition.', code: 'for (int number = 1; number <= 5; number++) {\n    if (number % 2 == 0) {\n        printf("%d is even\\n", number);\n    } else {\n        printf("%d is odd\\n", number);\n    }\n}', takeaway: 'Watch integer boundaries and update the loop variable so the condition eventually becomes false.', exercises: [{ prompt: 'Print integers from 10 down to 1.', answer: 'for (int number = 10; number >= 1; number--) {\n    printf("%d\\n", number);\n}' }, { prompt: 'Calculate the sum of integers from 1 through n.', answer: 'int total = 0;\nfor (int number = 1; number <= n; number++) {\n    total += number;\n}' }] },
      { title: 'Functions & arrays', summary: 'Functions can receive values and return results. Arrays store same-typed elements in contiguous memory and do not know their own length.', code: 'int sum_array(const int values[], int length) {\n    int total = 0;\n    for (int index = 0; index < length; index++) {\n        total += values[index];\n    }\n    return total;\n}', takeaway: 'Pass the array length alongside the array, and keep indexes within 0 to length - 1.', exercises: [{ prompt: 'Write a function that returns the larger of two integers.', answer: 'int larger(int left, int right) {\n    return left > right ? left : right;\n}' }, { prompt: 'Find the largest element in an integer array.', answer: 'int largest = values[0];\nfor (int index = 1; index < length; index++) {\n    if (values[index] > largest) largest = values[index];\n}' }] },
      { title: 'Pointers & structures', summary: 'A pointer stores an address. A struct groups related fields; using pointers lets a function modify a caller’s value.', code: '#include <stdio.h>\n\nstruct Student {\n    char name[32];\n    int mark;\n};\n\nvoid add_bonus(int *mark) {\n    *mark += 5;\n}', takeaway: 'Initialize pointers before dereferencing and track who owns dynamically allocated memory.', exercises: [{ prompt: 'Write a function that swaps two integers using pointers.', answer: 'void swap(int *left, int *right) {\n    int temporary = *left;\n    *left = *right;\n    *right = temporary;\n}' }, { prompt: 'Define a struct for a product with a name and quantity.', answer: 'struct Product {\n    char name[40];\n    int quantity;\n};' }] },
    ],
  },
  {
    id: 'cpp', name: 'C++', symbol: 'C++', level: 'Beginner to advanced', accent: '#b84b65', soft: '#fbecef',
    overview: 'C++ combines low-level control with modern abstractions. Start with types and flow, then use functions, standard containers, classes, and RAII.',
    modules: [
      { title: 'Types & standard I/O', summary: 'C++ has explicit types and stream-based input/output. Prefer standard library types such as std::string for text.', code: '#include <iostream>\n#include <string>\n\nint main() {\n    std::string name = "Asha";\n    int score = 87;\n    std::cout << name << " scored " << score << \'\\n\';\n}', takeaway: 'Use standard library abstractions where they improve safety and clarity; qualify names with std:: or an intentional using declaration.', exercises: [{ prompt: 'Read two integers and print their sum.', answer: 'int left, right;\nstd::cin >> left >> right;\nstd::cout << left + right << \'\\n\';' }, { prompt: 'Create a string and print its character count.', answer: 'std::string word = "practice";\nstd::cout << word.size() << \'\\n\';' }] },
      { title: 'Control flow & iteration', summary: 'Conditional statements and loops work much like C, with range-based for loops available for containers.', code: '#include <vector>\n\nstd::vector<int> values{3, 6, 9, 12};\nfor (int value : values) {\n    if (value % 2 == 0) {\n        std::cout << value << " is even\\n";\n    }\n}', takeaway: 'Prefer range-based loops when you do not need an index. Keep mutation and branching easy to scan.', exercises: [{ prompt: 'Count how many values in a vector are positive.', answer: 'int count = 0;\nfor (int value : values) {\n    if (value > 0) ++count;\n}' }, { prompt: 'Print the multiplication table for a chosen integer from 1 to 10.', answer: 'for (int multiplier = 1; multiplier <= 10; ++multiplier) {\n    std::cout << number * multiplier << \'\\n\';\n}' }] },
      { title: 'Functions & containers', summary: 'Functions express reusable operations. vector manages a dynamic sequence and algorithms provide common operations over ranges.', code: '#include <algorithm>\n#include <vector>\n\nstd::vector<int> scores{70, 88, 91};\nauto highest = *std::max_element(scores.begin(), scores.end());\nstd::sort(scores.begin(), scores.end());', takeaway: 'Use standard containers to manage memory and standard algorithms for well-known operations.', exercises: [{ prompt: 'Return the sum of all values in a vector.', answer: 'int total = 0;\nfor (int value : values) total += value;\nreturn total;' }, { prompt: 'Remove duplicate values from a sorted vector.', answer: 'values.erase(std::unique(values.begin(), values.end()), values.end());' }] },
      { title: 'Classes & resource safety', summary: 'Classes bundle data with behavior. Constructors establish valid state, and RAII ties resource lifetime to object lifetime.', code: '#include <string>\n\nclass Product {\npublic:\n    Product(std::string name, double price)\n        : name_(std::move(name)), price_(price) {}\n\n    double price() const { return price_; }\nprivate:\n    std::string name_;\n    double price_;\n};', takeaway: 'Initialize members in the constructor and prefer standard containers or smart pointers over manual new/delete.', exercises: [{ prompt: 'Create a Rectangle class with width, height, and an area() method.', answer: 'class Rectangle {\npublic:\n    Rectangle(double width, double height) : width_(width), height_(height) {}\n    double area() const { return width_ * height_; }\nprivate:\n    double width_, height_;\n};' }, { prompt: 'Use a try/catch block to handle an invalid argument.', answer: 'try {\n    if (amount <= 0) throw std::invalid_argument("amount must be positive");\n} catch (const std::invalid_argument& error) {\n    std::cerr << error.what();\n}' }] },
    ],
  },
  {
    id: 'javascript', name: 'JavaScript', symbol: 'JS', level: 'Beginner to advanced', accent: '#9a7a12', soft: '#f8f2d9',
    overview: 'A dynamic language for browsers and servers. Build from variables and functions through arrays, objects, modules, and asynchronous work.',
    modules: [
      { title: 'Values & variables', summary: 'Use const for bindings that should not be reassigned and let when reassignment is needed. JavaScript values include strings, numbers, booleans, arrays, objects, and null.', code: 'const learner = { name: "Asha", scores: [76, 91, 84] }\nconst average = learner.scores.reduce((sum, score) => sum + score, 0) / learner.scores.length\n\nconsole.log(`${learner.name}: ${average.toFixed(1)}`)', takeaway: 'Prefer const by default, use strict equality (===), and remember that objects and arrays are reference values.', exercises: [{ prompt: 'Use an array of three scores to calculate and print their average.', answer: 'const scores = [68, 82, 95]\nconst average = scores.reduce((sum, score) => sum + score, 0) / scores.length\nconsole.log(average)' }, { prompt: 'Convert the text "42" to a number and add 8.', answer: 'const value = Number("42")\nconsole.log(value + 8)' }] },
      { title: 'Conditions & loops', summary: 'if/else branches on truthy conditions. for...of iterates values in iterable collections; while repeats until a condition changes.', code: 'const values = [3, 6, 9, 12]\nfor (const value of values) {\n  if (value % 2 === 0) {\n    console.log(`${value} is even`)\n  } else {\n    console.log(`${value} is odd`)\n  }\n}', takeaway: 'Use strict comparisons and choose a loop that makes the iteration intent clear.', exercises: [{ prompt: 'Print every even number from 2 through 20.', answer: 'for (let number = 2; number <= 20; number += 2) {\n  console.log(number)\n}' }, { prompt: 'Return the largest number from an array without sorting it.', answer: 'const largest = values.reduce((best, value) => value > best ? value : best, values[0])' }] },
      { title: 'Functions & objects', summary: 'Functions can be declared, assigned to variables, and passed around. Objects hold related values and methods.', code: 'function countWords(text) {\n  const counts = {}\n  for (const word of text.toLowerCase().split(/\\s+/)) {\n    counts[word] = (counts[word] ?? 0) + 1\n  }\n  return counts\n}\n\nconsole.log(countWords("code well code often"))', takeaway: 'Return values instead of relying on side effects when building reusable functions; validate object data at boundaries.', exercises: [{ prompt: 'Write an arrow function that returns the square of a number.', answer: 'const square = value => value * value' }, { prompt: 'Create an object for a book with title and author fields.', answer: 'const book = {\n  title: "The Pragmatic Programmer",\n  author: "Andy Hunt"\n}' }] },
      { title: 'Modules & async work', summary: 'Modules divide applications into reusable files. Promises and async/await make asynchronous operations easier to compose.', code: 'async function loadProfile(url) {\n  try {\n    const response = await fetch(url)\n    if (!response.ok) throw new Error("Request failed")\n    return await response.json()\n  } catch (error) {\n    console.error(error.message)\n  }\n}', takeaway: 'Check HTTP response status, handle rejected operations, and keep asynchronous errors inside a clear boundary.', exercises: [{ prompt: 'Filter an array to keep only positive numbers.', answer: 'const positive = values.filter(value => value > 0)' }, { prompt: 'Use Promise.all to wait for two fetch requests.', answer: 'const [users, posts] = await Promise.all([\n  fetch("/api/users").then(response => response.json()),\n  fetch("/api/posts").then(response => response.json())\n])' }] },
    ],
  },
  {
    id: 'sql', name: 'SQL', symbol: 'SQL', level: 'Beginner to advanced', accent: '#287f9d', soft: '#e7f3f6',
    overview: 'A declarative language for relational data. Learn to select and filter rows, aggregate results, join tables, and change data safely.',
    modules: [
      { title: 'Select & filter', summary: 'SELECT chooses columns, FROM chooses a table, and WHERE filters rows. ORDER BY controls the returned sort order.', code: 'SELECT name, score\nFROM learners\nWHERE score >= 75\nORDER BY score DESC, name ASC;', takeaway: 'Filter rows with WHERE before grouping. Use explicit column names instead of SELECT * in stable application queries.', exercises: [{ prompt: 'Select product names priced below 20, ordered from lowest price to highest.', answer: 'SELECT name, price\nFROM products\nWHERE price < 20\nORDER BY price ASC;' }, { prompt: 'Find learners whose names begin with A.', answer: 'SELECT name\nFROM learners\nWHERE name LIKE \'A%\';' }] },
      { title: 'Aggregates & groups', summary: 'COUNT, SUM, AVG, MIN, and MAX summarize rows. GROUP BY creates one result per group; HAVING filters those groups.', code: 'SELECT department,\n       COUNT(*) AS team_size,\n       AVG(salary) AS average_salary\nFROM employees\nGROUP BY department\nHAVING COUNT(*) >= 3\nORDER BY average_salary DESC;', takeaway: 'Use WHERE for individual rows and HAVING for grouped results. Give calculated columns readable aliases.', exercises: [{ prompt: 'Count orders per customer and show customers with more than five orders.', answer: 'SELECT customer_id, COUNT(*) AS order_count\nFROM orders\nGROUP BY customer_id\nHAVING COUNT(*) > 5;' }, { prompt: 'Calculate the total quantity sold for each product.', answer: 'SELECT product_id, SUM(quantity) AS units_sold\nFROM order_items\nGROUP BY product_id;' }] },
      { title: 'Joins & relationships', summary: 'Joins combine related rows across tables. INNER JOIN keeps matches; LEFT JOIN also retains every row from the left side.', code: 'SELECT customers.name, orders.order_date, orders.total\nFROM customers\nLEFT JOIN orders\n  ON orders.customer_id = customers.id\nORDER BY customers.name, orders.order_date;', takeaway: 'Join on the actual key relationship and decide whether unmatched rows should be included.', exercises: [{ prompt: 'List each order ID alongside the name of the customer who placed it.', answer: 'SELECT orders.id, customers.name\nFROM orders\nINNER JOIN customers\n  ON customers.id = orders.customer_id;' }, { prompt: 'Find customers who have not placed any orders.', answer: 'SELECT customers.name\nFROM customers\nLEFT JOIN orders\n  ON orders.customer_id = customers.id\nWHERE orders.id IS NULL;' }] },
      { title: 'Subqueries & safe updates', summary: 'Subqueries and common table expressions make multi-step reads easier to follow. Use transactions to group related writes.', code: 'WITH department_averages AS (\n  SELECT department_id, AVG(salary) AS avg_salary\n  FROM employees\n  GROUP BY department_id\n)\nSELECT employees.name, employees.salary\nFROM employees\nJOIN department_averages USING (department_id)\nWHERE employees.salary > department_averages.avg_salary;', takeaway: 'Preview the rows matched by a condition before an UPDATE or DELETE, and use transactions when several writes must succeed together.', exercises: [{ prompt: 'Find products priced above the overall average price.', answer: 'SELECT name, price\nFROM products\nWHERE price > (SELECT AVG(price) FROM products);' }, { prompt: 'Increase the price of one chosen product by 5 percent.', answer: 'BEGIN;\nUPDATE products\nSET price = price * 1.05\nWHERE id = 42;\nCOMMIT;' }] },
    ],
  },
]

const lessonDetails = {
  python: [
    { concept: 'A variable is a name bound to a value. Python keeps track of each value type at runtime, while lists let one name hold an ordered collection.', steps: ['name stores the text Asha; marks stores three integers.', 'sum(marks) adds every score, and len(marks) tells us how many scores there are.', 'Dividing the total by the count gives the mean; the f-string formats it to one decimal place.'], result: 'Asha: 83.7', pitfall: 'input() returns text. Convert numeric input with int() or float() before doing arithmetic.', question: 'Why divide by len(marks) instead of the number 3?', answer: 'Using the collection length keeps the calculation correct if the number of scores changes.' },
    { concept: 'A condition selects which block runs. A loop repeats a block, and range(start, stop) generates values up to, but not including, stop.', steps: ['range(1, 8) produces 1 through 7.', 'The remainder operator checks whether number divides evenly by 2.', 'Exactly one print branch runs for each number.'], result: 'The loop prints seven lines, beginning with 1 is odd and ending with 7 is odd.', pitfall: 'The range stop value is exclusive. Use range(1, 8) when the intended last number is 7.', question: 'Why does range(2, 21, 2) include 20?', answer: 'The step is 2 and the generated values stop before 21, so 20 is the last value included.' },
    { concept: 'A function gives a reusable name to a transformation. A dictionary maps each distinct word to the number of times it has appeared.', steps: ['lower() normalizes letter case, and split() separates the text into words.', 'get(word, 0) reads the current count or supplies zero for a word seen for the first time.', 'The count is increased and stored back under that word.'], result: "{'code': 2, 'well': 1, 'often': 1}", pitfall: 'This example treats punctuation as part of a word. Real text counting often needs token cleanup before counting.', question: 'Why does get() use 0 as its default?', answer: 'A new word has no dictionary entry yet, so zero is the correct starting count before adding one.' },
    { concept: 'A class describes a kind of object; each object stores its own state. Methods define the operations allowed on that state, and exceptions signal invalid operations.', steps: ['BankAccount defines owner and balance for each account instance.', '__init__ runs when an account is created and gives balance a safe starting value.', 'deposit rejects non-positive amounts, then updates this account balance.'], result: 'After depositing 50 into a new account, account.balance is 50.', pitfall: 'Validate values before changing object state. For files, use with open(...) so the file closes even when an error occurs.', question: 'What happens if deposit receives 0?', answer: 'The method raises ValueError before modifying the balance.' },
  ],
  java: [
    { concept: 'Java requires variables to declare their types. The main method is the program entry point, and arrays have a fixed size once created.', steps: ['name is a String, marks is an int array, and total starts at zero.', 'The enhanced for loop visits each mark and adds it to total.', 'Both total and marks.length are integers, so integer division truncates the fractional part.'], result: 'The program prints Asha: 83 because 251 / 3 is integer division.', pitfall: 'Cast one operand to double before division when a fractional average is required.', question: 'How would you keep the decimal part of the average?', answer: 'Change the expression to (double) total / marks.length so Java performs floating-point division.' },
    { concept: 'A condition is evaluated from top to bottom. The first true branch runs, and the remaining branches are skipped.', steps: ['score >= 90 is checked first and is false for 82.', 'score >= 75 is then true, so the program prints B.', 'The final else only runs when every earlier condition is false.'], result: 'For score 82, the output is B.', pitfall: 'Order overlapping ranges from the highest threshold to the lowest, or a broad condition can hide later branches.', question: 'Which branch runs when score is exactly 75?', answer: 'The second branch runs because 75 >= 75 is true.' },
    { concept: 'A method declares the inputs it needs and the type it returns. ArrayList is a resizable collection, unlike a fixed-length array.', steps: ['The method receives an ArrayList of Integer values.', 'The loop totals the values, then the cast converts the total to double.', 'ArrayList add() appends values and grows the collection when needed.'], result: 'For scores 80 and 90, average(scores) returns 85.0.', pitfall: 'Check for an empty list before dividing by its size; dividing by zero is not a valid average.', question: 'Why cast total before dividing by values.size()?', answer: 'The cast selects floating-point division and preserves fractional results.' },
    { concept: 'A class is a blueprint; each constructor call initializes a separate object. A try/catch block handles a specific operation that may fail.', steps: ['Product declares fields that every product object will have.', 'The constructor copies its arguments into the new object using this.', 'Integer.parseInt can throw NumberFormatException, which the catch block handles.'], result: 'The text 3 parses successfully, so no error message is printed.', pitfall: 'Catch only errors you can handle. Making fields private also prevents callers from bypassing validation.', question: 'What happens if the text is three instead of 3?', answer: 'parseInt throws NumberFormatException and the catch block prints Enter a whole number.' },
  ],
  c: [
    { concept: 'C variables have fixed declared types. Formatted I/O uses format specifiers to convert between typed values and text.', steps: ['The character array stores a null-terminated name.', 'score stores an integer value.', 'printf replaces %s with the string and %d with the integer.'], result: 'The program prints Asha scored 87 followed by a newline.', pitfall: 'The format specifier must match the argument type. A mismatch can cause undefined behavior.', question: 'Why does scanf need &value for an integer?', answer: 'scanf needs the address of value so it can write the input into that variable.' },
    { concept: 'A loop repeats while its condition is true. Inside the loop, a remainder check can divide the values into even and odd groups.', steps: ['number begins at 1.', 'After each iteration, number++ advances it by one.', 'The loop ends after processing 5 because the next value, 6, fails number <= 5.'], result: 'It prints five lines, classifying 1, 3, and 5 as odd and 2 and 4 as even.', pitfall: 'Use <= when the final value should be included; using < 5 would omit 5.', question: 'What change prints only even values?', answer: 'Keep the loop and print inside an if condition that checks number % 2 == 0.' },
    { concept: 'A function receives an array address and a separate length. The array itself does not carry its element count into the function.', steps: ['total starts at zero so it can accumulate every element.', 'The index starts at zero because C arrays are zero-based.', 'The condition index < length prevents reading beyond the final valid index.'], result: 'For values {2, 4, 6} and length 3, the function returns 12.', pitfall: 'An array with length n has valid indexes 0 through n - 1. Accessing index n is out of bounds.', question: 'Why does the loop use index < length?', answer: 'The final valid index is length - 1, so the loop must stop before index reaches length.' },
    { concept: 'A pointer stores the address of another value. A struct groups related fields under one type name.', steps: ['The parameter int *mark receives an address, not a copy of the integer.', '*mark reads or changes the integer at that address.', 'The Student struct keeps a name and a mark together as one record.'], result: 'Calling add_bonus(&score) changes the caller’s score by five.', pitfall: 'Only dereference a pointer that points to a valid object. An uninitialized pointer does not have a safe target.', question: 'What is the difference between mark and *mark?', answer: 'mark is the address; *mark is the integer value stored at that address.' },
  ],
  cpp: [
    { concept: 'C++ uses explicit types and stream objects for input and output. std::string manages text length and storage for you.', steps: ['The include lines make iostream and string declarations available.', 'name and score hold a string and integer.', 'The insertion operator << sends each value to the output stream in order.'], result: 'The output is Asha scored 87 followed by a newline.', pitfall: 'Use std::string for ordinary text rather than raw character buffers unless low-level interoperability is required.', question: 'What does std::cout represent?', answer: 'It is the standard output stream, usually connected to the terminal.' },
    { concept: 'Range-based for loops iterate directly over each element in a container. Conditions can then decide which values need processing.', steps: ['The vector contains four integers.', 'Each loop iteration copies the next value into value.', 'Only values with remainder zero when divided by two are printed.'], result: 'The program prints 6 is even and 12 is even.', pitfall: 'A range-based loop is ideal when you need values, not indexes. Use a reference when you need to modify elements without copying.', question: 'How would you avoid copying each element?', answer: 'Write for (const int& value : values) when the loop only reads values.' },
    { concept: 'Standard containers manage their elements, and standard algorithms implement common operations over iterator ranges.', steps: ['scores.begin() and scores.end() define the range of elements.', 'max_element returns an iterator to the largest element, so * retrieves the value.', 'sort reorders the vector in ascending order.'], result: 'highest is 91; after sorting, scores contains 70, 88, 91.', pitfall: 'max_element returns an iterator, not the value itself. The vector must also be non-empty before dereferencing it.', question: 'Why does unique usually pair with sort?', answer: 'unique only removes adjacent duplicates, so sorting first brings equal values next to each other.' },
    { concept: 'A class controls which members are public and private. RAII connects resource lifetime to object lifetime, reducing manual cleanup.', steps: ['The constructor receives the initial name and price.', 'The initializer list builds name_ and sets price_ before the constructor body.', 'The public price() method exposes a read-only view of the private price.'], result: 'A Product object owns its std::string member, which cleans itself up when the object leaves scope.', pitfall: 'Do not expose mutable fields when they can break an object invariant; validate constructor inputs when needed.', question: 'Why is price() marked const?', answer: 'The const qualifier promises that calling price() will not modify the Product object.' },
  ],
  javascript: [
    { concept: 'JavaScript values have runtime types. const prevents rebinding a variable, while arrays and objects still hold mutable data.', steps: ['learner groups a name and score array inside one object.', 'reduce visits each score and accumulates a total.', 'The total is divided by the number of scores and formatted to one decimal place.'], result: 'The console prints Asha: 83.7.', pitfall: 'const protects the binding, not the contents of an object. Use strict equality === to avoid implicit type conversion.', question: 'Can learner.scores still be changed even though learner is const?', answer: 'Yes. The learner variable cannot be reassigned, but its object and nested array remain mutable.' },
    { concept: 'if/else selects a branch; for...of visits values from an iterable such as an array.', steps: ['The loop reads one value at a time from values.', 'The strict equality check compares the remainder to numeric zero.', 'The matching branch logs the classification before the next value is read.'], result: 'The output classifies 3 and 9 as odd and 6 and 12 as even.', pitfall: 'Use === rather than == so JavaScript does not silently convert types during comparison.', question: 'Why use for...of instead of for...in for this array?', answer: 'for...of yields the array values; for...in yields property keys such as index strings.' },
    { concept: 'Functions can be passed as values. An object stores related data, while a dictionary-style object can accumulate counts by key.', steps: ['The text is normalized to lowercase and split at whitespace.', 'The loop visits each resulting word.', 'The nullish coalescing operator supplies zero only when no count exists yet.'], result: 'The count object contains code: 2, well: 1, and often: 1.', pitfall: 'Splitting on spaces does not remove punctuation. Normalize tokens when punctuation should not change word identity.', question: 'Why use ?? instead of || for the missing count?', answer: '?? falls back only for null or undefined, while || also treats valid values like 0 as missing.' },
    { concept: 'A Promise represents work that may finish later. async/await lets sequential asynchronous steps read like ordinary control flow.', steps: ['fetch starts a request and await pauses this function until the response arrives.', 'response.ok checks the HTTP status because fetch does not reject for 404 or 500 responses.', 'json() parses the response body; catch handles network or parsing errors.'], result: 'The function returns parsed JSON for a successful response and logs an error if a step fails.', pitfall: 'A resolved fetch Promise does not guarantee success. Check response.ok before trusting the body.', question: 'Does fetch reject automatically when a server returns 404?', answer: 'No. The Promise normally resolves with a Response; check response.ok and handle the status yourself.' },
  ],
  sql: [
    { concept: 'SQL describes the rows and columns you want, rather than the step-by-step loop to retrieve them. WHERE filters rows before they are returned.', steps: ['FROM identifies the source table.', 'WHERE keeps only learners whose score is at least 75.', 'ORDER BY sorts qualifying rows by score descending, then name ascending for ties.'], result: 'The result contains only qualifying names and scores, highest score first.', pitfall: 'Text values use quotes, but identifiers usually do not. Use parameters for values supplied by users.', question: 'What does ASC do when no direction is written?', answer: 'Ascending order is the default, so name ASC makes the tie-break order explicit.' },
    { concept: 'Aggregate functions summarize many rows. GROUP BY creates one group per department, and HAVING filters the grouped results.', steps: ['Rows are grouped by department.', 'COUNT and AVG calculate one team size and average salary per group.', 'HAVING keeps only groups with at least three employees.'], result: 'Each returned row represents one qualifying department with its count and average salary.', pitfall: 'A selected column must be grouped or aggregated. Use WHERE for row filters and HAVING for aggregate filters.', question: 'Why is COUNT(*) > 5 placed in HAVING rather than WHERE?', answer: 'The count exists only after rows have been grouped, so it must be filtered with HAVING.' },
    { concept: 'A join combines rows by matching related key values. INNER JOIN keeps matches; LEFT JOIN preserves every row from its left table.', steps: ['customers is the left table and orders is joined by customer_id.', 'A customer with no order still appears because this is a LEFT JOIN.', 'Missing order columns are NULL; the final sort arranges customer and order dates.'], result: 'Customers appear with their orders; customers without orders have NULL order fields.', pitfall: 'A one-to-many relationship can create several output rows for one customer. Do not assume a join returns one row per left-side record.', question: 'How can you find customers with no orders?', answer: 'Keep the LEFT JOIN and filter for rows where the joined orders.id IS NULL.' },
    { concept: 'A common table expression names an intermediate result. A transaction groups writes so they can be committed together or rolled back.', steps: ['The CTE calculates one average salary per department.', 'The main query joins each employee to their department average.', 'The WHERE condition keeps employees earning above that department average.'], result: 'The query returns employees whose salary is above their own department average.', pitfall: 'The sample update uses id = 42 as a placeholder. Always verify the WHERE clause selects the intended rows before committing a change.', question: 'What should you do if a multi-step update fails before it is complete?', answer: 'Roll back the transaction so partial changes are not left behind.' },
  ],
}

const selectedLanguage = ref('python')
const selectedModule = ref(0)
const mode = ref('learn')
const practiceSearch = ref('')
const copied = ref(false)
const activeLanguage = computed(() => languages.find((language) => language.id === selectedLanguage.value) || languages[0])
const currentModules = computed(() => getLanguagePathway(
  activeLanguage.value.id,
  activeLanguage.value.modules,
  lessonDetails[activeLanguage.value.id],
))
const currentModule = computed(() => currentModules.value[selectedModule.value])
const currentDetails = computed(() => currentModule.value.details)
const exerciseCount = computed(() => currentModules.value.reduce((total, module) => total + module.exercises.length, 0))
const filteredExercises = computed(() => currentModules.value.flatMap((module) =>
  module.exercises.map((exercise, index) => ({
    ...exercise,
    module: module.title,
    id: `${module.title}-${index}`,
  })),
).filter((exercise) => `${exercise.module} ${exercise.prompt}`.toLowerCase().includes(practiceSearch.value.trim().toLowerCase())))

function chooseLanguage(languageId) {
  selectedLanguage.value = languageId
  selectedModule.value = 0
  practiceSearch.value = ''
  mode.value = 'learn'
}

async function copyCode() {
  try {
    await navigator.clipboard.writeText(currentModule.value.code)
    copied.value = true
    setTimeout(() => { copied.value = false }, 1600)
  } catch {
    copied.value = false
  }
}

watch([selectedLanguage, selectedModule], () => { copied.value = false })
</script>

<style scoped>
.lesson-nav{max-height:calc(100vh - 112px);overflow-y:auto;overscroll-behavior:contain}.lesson-link{align-items:flex-start}.lesson-link-copy{display:grid;min-width:0;gap:4px}.lesson-link-copy>span{line-height:1.4}.lesson-link-copy small{color:#8793a6;font-size:9px;font-weight:600;line-height:1.2}.lesson-link.selected .lesson-link-copy small{color:var(--language-accent)}@media(max-width:600px){.lesson-nav{max-height:none;overflow:visible}}
.explanation-block{display:grid;gap:0;margin:0 0 16px;border-top:1px solid #e8edf2}.concept-note,.walkthrough-note{padding:15px 0;border-bottom:1px solid #edf1f4}.explanation-label{margin:0 0 7px;color:var(--language-accent);font-size:9px;font-weight:850;letter-spacing:.8px}.concept-note>p:last-child{max-width:780px;margin:0;color:#3e4b60;font-size:12px;line-height:1.75}.walkthrough-note ol{display:grid;gap:9px;margin:0;padding:0;list-style:none;counter-reset:lesson-step}.walkthrough-note li{display:grid;grid-template-columns:24px minmax(0,1fr);align-items:start;gap:8px;color:#526078;font-size:11px;line-height:1.7;counter-increment:lesson-step}.walkthrough-note li::before{display:grid;width:20px;height:20px;place-items:center;border-radius:50%;background:var(--language-soft);color:var(--language-accent);font-size:9px;font-weight:800;content:counter(lesson-step)}.explanation-bottom{display:grid;grid-template-columns:1fr 1fr;gap:14px;padding:14px 0;border-bottom:1px solid #edf1f4}.result-note,.pitfall-note{min-width:0}.result-note>p:last-child,.pitfall-note>p:last-child{margin:0;color:#526078;font-size:11px;line-height:1.65}.pitfall-note .explanation-label{color:#bd6a3b}.understanding-check{padding:13px 0 3px}.understanding-check summary{color:#36445a;font-size:11px;font-weight:750;line-height:1.6;cursor:pointer}.understanding-check summary:hover{color:var(--language-accent)}.understanding-check>p{margin:9px 0 0;padding:10px 12px;border-left:3px solid var(--language-accent);background:var(--language-soft);color:#435167;font-size:11px;line-height:1.65}
.learn-portal{display:grid;gap:20px;max-width:1180px;margin:0 auto;padding:10px 0 56px;color:#19233a}.learn-heading{display:flex;align-items:end;justify-content:space-between;gap:24px;padding:22px 0 8px}.eyebrow{margin:0 0 7px;color:#68758a;font-size:10px;font-weight:800;letter-spacing:1.2px}.learn-heading h1{max-width:720px;margin:0;color:#17233a;font-size:clamp(27px,4vw,36px);line-height:1.12}.learn-heading>div:first-child>p:last-child{margin:10px 0 0;color:#68758a;font-size:14px;line-height:1.6}.language-count{display:grid;min-width:110px;justify-items:end;gap:2px;color:#68758a;font-size:11px}.language-count strong{color:#17233a;font-size:27px}.language-picker{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:8px}.language-option{display:flex;min-width:0;align-items:center;justify-content:center;gap:9px;padding:10px 8px;border:1px solid #dfe5ec;border-radius:8px;background:#fff;color:#405067;font-size:12px;font-weight:700;cursor:pointer;transition:border-color .15s,background .15s,color .15s}.language-option:hover{border-color:#b9c5d3;background:#f8fafc}.language-option.selected{border-color:var(--language-accent);background:var(--language-soft);color:#18223a;box-shadow:inset 0 0 0 1px var(--language-accent)}.language-symbol{display:grid;width:27px;height:27px;flex:0 0 auto;place-items:center;border-radius:6px;background:#eef2f6;color:#26344b;font-size:10px;font-weight:850}.language-option.selected .language-symbol{background:var(--language-accent);color:#fff}.track-intro{display:flex;align-items:center;gap:16px;padding:20px;border:1px solid #e1e7ee;border-left:4px solid var(--language-accent);border-radius:8px;background:linear-gradient(105deg,var(--language-soft),#fff 58%)}.track-mark{display:grid;width:54px;height:54px;flex:0 0 auto;place-items:center;border:1px solid color-mix(in srgb,var(--language-accent) 35%,#fff);border-radius:8px;background:#fff;color:var(--language-accent);font-size:13px;font-weight:850}.track-copy{min-width:0;flex:1}.track-copy .eyebrow{margin-bottom:4px;color:var(--language-accent)}.track-copy h2{margin:0;color:#19233a;font-size:22px}.track-copy>p:last-child{max-width:720px;margin:5px 0 0;color:#59677c;font-size:12px;line-height:1.55}.track-counts{display:grid;gap:7px;flex:0 0 auto;color:#59677c;font-size:11px}.track-counts strong{color:#19233a}.study-toolbar{display:flex;align-items:center;justify-content:space-between;gap:16px}.mode-switch{display:inline-flex;gap:3px;padding:3px;border:1px solid #dfe5ec;border-radius:8px;background:#f0f3f7}.mode-switch button{min-width:82px;padding:7px 12px;border:0;border-radius:6px;background:transparent;color:#5e6b80;font-size:12px;font-weight:750;cursor:pointer}.mode-switch button.active{background:#fff;color:#19233a;box-shadow:0 1px 3px #16213a20}.mode-caption{color:#748197;font-size:11px}.lesson-layout{display:grid;grid-template-columns:240px minmax(0,1fr);align-items:start;gap:14px}.lesson-nav,.lesson-panel,.practice-panel{border:1px solid #e1e7ee;border-radius:8px;background:#fff}.lesson-nav{position:sticky;top:94px;padding:15px}.lesson-nav h3{margin:0 0 12px;color:#19233a;font-size:12px}.lesson-link{display:flex;width:100%;align-items:center;gap:10px;padding:10px 8px;border:0;border-radius:6px;background:transparent;color:#526078;text-align:left;font-size:11px;font-weight:650;cursor:pointer}.lesson-link:hover{background:#f5f7fa}.lesson-link.selected{background:var(--language-soft);color:var(--language-accent)}.lesson-index{color:#8b96a8;font-size:10px;font-variant-numeric:tabular-nums}.lesson-link.selected .lesson-index{color:var(--language-accent);font-weight:800}.lesson-panel{min-width:0;padding:22px}.lesson-heading{display:flex;align-items:center;justify-content:space-between;gap:12px}.lesson-heading .eyebrow{color:var(--language-accent)}.lesson-heading h3,.practice-heading h3{margin:0;color:#19233a;font-size:21px}.copy-code{padding:7px 10px;border:1px solid #d9e0e8;border-radius:6px;background:#fff;color:#526078;font-size:10px;font-weight:700;cursor:pointer}.copy-code:hover{border-color:var(--language-accent);color:var(--language-accent)}.lesson-summary{max-width:780px;margin:12px 0 16px;color:#59677c;font-size:13px;line-height:1.65}.code-window{overflow:hidden;border:1px solid #dfe5ec;border-radius:7px;background:#111b2b}.code-window-bar{display:flex;align-items:center;justify-content:space-between;padding:9px 13px;border-bottom:1px solid #283449;color:#b5c1d3;font-size:10px}.code-dot{width:7px;height:7px;border-radius:50%;background:var(--language-accent)}.code-window pre{overflow:auto;margin:0;padding:17px;color:#e5edf7;font-family:Consolas,'Courier New',monospace;font-size:12px;line-height:1.7;tab-size:4}.code-window code,.exercise-content pre code{font-family:inherit}.takeaway{display:grid;grid-template-columns:90px 1fr;gap:12px;margin-top:14px;padding:12px 14px;border-left:3px solid var(--language-accent);border-radius:0 6px 6px 0;background:var(--language-soft)}.takeaway span{color:var(--language-accent);font-size:9px;font-weight:850;letter-spacing:.8px}.takeaway p{margin:0;color:#45546a;font-size:11px;line-height:1.55}.lesson-footer{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:16px;color:#768398;font-size:10px}.lesson-footer button{padding:8px 10px;border:1px solid #dfe5ec;border-radius:6px;background:#fff;color:#27364c;font-size:10px;font-weight:750;cursor:pointer}.lesson-footer button:hover{border-color:var(--language-accent);color:var(--language-accent)}.lesson-footer button span{margin-left:5px}.practice-panel{padding:20px}.practice-heading{display:flex;align-items:end;justify-content:space-between;gap:16px;padding-bottom:15px;border-bottom:1px solid #e8edf2}.practice-heading .eyebrow{color:var(--language-accent)}.practice-heading p:last-child{margin:7px 0 0;color:#718096;font-size:11px}.exercise-search input{width:190px;height:36px;padding:0 10px;border:1px solid #dfe5ec;border-radius:6px;background:#fbfcfd;color:#19233a;font:inherit;font-size:11px}.exercise-row{display:grid;grid-template-columns:32px minmax(0,1fr);gap:12px;padding:16px 3px;border-bottom:1px solid #edf1f4}.exercise-row:last-child{border-bottom:0}.exercise-number{display:grid;width:28px;height:28px;place-items:center;border-radius:6px;background:var(--language-soft);color:var(--language-accent);font-size:10px;font-weight:800}.exercise-topic{color:var(--language-accent);font-size:9px;font-weight:800;letter-spacing:.6px;text-transform:uppercase}.exercise-content h4{margin:5px 0 9px;color:#26344a;font-size:13px;font-weight:650;line-height:1.5}.exercise-content details{color:#647287;font-size:10px}.exercise-content summary{width:max-content;max-width:100%;color:#526078;font-weight:750;cursor:pointer}.exercise-content summary:hover{color:var(--language-accent)}.exercise-content pre{overflow:auto;margin:9px 0 0;padding:12px;border-radius:6px;background:#111b2b;color:#e5edf7;font-size:11px;line-height:1.6}.empty-exercises{padding:18px 0;color:#748197;font-size:12px}.sr-only{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap}@media(max-width:820px){.language-picker{grid-template-columns:repeat(3,minmax(0,1fr))}.lesson-layout{grid-template-columns:190px minmax(0,1fr)}.track-intro{align-items:flex-start;flex-wrap:wrap}.track-counts{width:100%;grid-template-columns:repeat(2,max-content);gap:16px;padding-left:70px}}@media(max-width:600px){.learn-portal{gap:14px;padding-top:4px}.learn-heading{align-items:flex-start;padding-top:12px}.learn-heading h1{font-size:27px}.learn-heading>div:first-child>p:last-child{font-size:12px}.language-count{min-width:60px}.language-count strong{font-size:21px}.language-count span{max-width:64px;text-align:right;font-size:9px}.language-picker{grid-template-columns:repeat(2,minmax(0,1fr));gap:6px}.language-option{justify-content:flex-start;padding:8px;font-size:11px}.track-intro{gap:11px;padding:14px}.track-mark{width:44px;height:44px}.track-copy h2{font-size:19px}.track-copy>p:last-child{font-size:11px}.track-counts{padding-left:55px;font-size:10px}.mode-caption{max-width:160px;text-align:right;font-size:9px}.lesson-layout{grid-template-columns:1fr}.lesson-nav{position:static;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4px;padding:10px}.lesson-nav h3{grid-column:1/-1;margin-bottom:3px}.lesson-link{min-height:42px;padding:7px;font-size:10px}.lesson-panel,.practice-panel{padding:15px}.lesson-heading h3,.practice-heading h3{font-size:18px}.lesson-summary{font-size:12px}.code-window pre{font-size:11px}.takeaway{grid-template-columns:1fr;gap:5px}.lesson-footer{align-items:flex-start;flex-direction:column}.practice-heading{align-items:flex-start;flex-direction:column}.exercise-search,.exercise-search input{width:100%}}
.topic-breakdown{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px;padding:14px 0;border-bottom:1px solid #edf1f4}.topic-breakdown>.explanation-label{grid-column:1/-1;margin:0}.topic-breakdown-item{padding:10px 12px;border-left:2px solid var(--language-accent);border-radius:0 6px 6px 0;background:var(--language-soft)}.topic-breakdown-item h4{margin:0 0 5px;color:#27364c;font-size:11px}.topic-breakdown-item p{margin:0;color:#526078;font-size:10px;line-height:1.6}@media(max-width:600px){.topic-breakdown{grid-template-columns:1fr}}
</style>