# File Handling
## what is file handling? 
* file handling is the process of using a program to `create`, `open`, `read`, `write`, `append to`, and `close files`

## what is a file path ?
*a path tells the computer where to find a file or where to create one*
* the keyword `open` is the `function` then inside the function we pass in `two` argument (`filename.txt` and `mode`) the filename is the name that one gave to his or her .txt or .csv files. *while* the `mode` is what you intend to do with the file. common modes are `r`-> [read] `w` -> [write] `a` -> [append] `x` -> [create exclusively] 

## the most dangerous mistake is using `w` when you meant [a] or [r]

# understanding read(), readline() and readlines()
these are three methods and all reads text, but they behave differently.

* read() this reads all remaining content which is best for `small` files when you want the `whole` contents as one `string`.

* readline(): readline helps to read `one` line at a `time` and reading one line at a times makes readline ends with a `new line`. also u can use [`readlines()`] but readlines just read all the content in the file and return the contents in one line as in jampacking them together but into a list.

**you can use `tell()` to inspect the current position of the characters or things that  is inside the file `then` use `seek()` to move seek() just like moving to the next indexes**

# reading anad writing to BINARY FILE
 examples of binary files are 
* `.jpg`
* `.pdf`
* `.zip`
and many other audio and video formats

