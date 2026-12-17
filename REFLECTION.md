# Reflection

Reusing the original arithmetic functions shortened development time and avoided unnecessary code duplication. 
By importing the existing arithmetic functions, I could focus on implementing the batch calculator. 
This made the program easier to maintain, as changes to the original arithmetic functions would automatically be copied over to the batch calculator.
I used tuples in process_calculation because they let a single function return multiple values in a consistent structure. 
This meant the function could return a status, result, and error message without needing multiple return statements. 
It also made handling successful calculations and errors much simpler for the batch runner.
The valid_operations array made validating operations easier by providing a centralized list of accepted operations. 
However, if the array is not updated whenever a new operation is introduced, it could incorrectly be rejected as invalid. 
Another important design decision was handling errors without causing the entire batch process to crash. 
This allowed valid calculations to continue even when certain entries contained errors. 
As a result, only the incorrect data needed to be reviewed and corrected afterwards, rather than having to rerun the entire batch. 
This makes the program more reliable and practical when processing larger data sets.

Throughout development, I used pytest to test the functionality of the batch calculator and ensure it behaved as expected. 
I created tests covering all four arithmetic operations, including negative numbers, decimal values and inputs containing whitespace. 
I also tested invalid operations and division by zero to ensure that errors were identified and correctly processed. 

The check script provided an automated way of running the required tests and checking that the code worked correctly. 
I also implemented a Git pre-commit hook that executes this script before allowing a commit. 
This helps prevent faulty code from being committed to the repository. 
Having the checks run automatically also reduces the possibility of forgetting to test changes manually. 
However, the pre-commit hook is only an additional safeguard, as it can be bypassed, making independent CI checks important.

Due to time constraints, I was unable to complete the entire container aspect of the coursework. 
I created a Dockerfile intended to allow the batch runner to execute within a contained environment. 
Although this was not fully completed, it provided an introduction to using containers to separate an application from its host environment.

If additional development time were available, I would focus on completing the container process and ensuring that all required files and dependencies were included. 
This would allow the application to run independently. 
I would also implement more arithmetic operations to expand the calculators functionality.