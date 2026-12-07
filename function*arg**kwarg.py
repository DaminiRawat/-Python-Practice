call_log = {}
# DOUBT: What is call_log? -> It is the NOTEBOOK. A variable (dictionary) that stores data.
# It starts empty {} and is outside the function so it survives between calls.


def log_call(func_name, *args, **kwargs):
    # DOUBT: What is log_call? -> It is the WRITER. A function that adds entries to the notebook.
    # DOUBT: What is func_name? -> The label for this entry, e.g. "pizza_order".
    # DOUBT: What is *args? -> Collects all extra UNNAMED values into a tuple, e.g. (2, "pizzas").
    # DOUBT: What is **kwargs? -> Collects all extra NAMED values into a dictionary, e.g. {"topping": "extra cheese"}.

    call_log[func_name] = {"args": args, "kwargs": kwargs}
    # DOUBT: What does this line do? -> Writes into the notebook: under the label func_name,
    # it stores a small dictionary holding the args and the kwargs.

    return call_log
    # DOUBT: Why return? -> Sends the notebook back to whoever called the function,
    # so the result can be caught in a variable and reused (not just printed).


log_call("pizza_order", 2, "pizzas", topping="extra cheese")
# DOUBT: How does Python split these values?
# "pizza_order"          -> func_name (first value)
# 2, "pizzas"            -> args (no names, so they go in a tuple)
# topping="extra cheese" -> kwargs (has a name, so it goes in a dictionary)
# DOUBT: Why no "highest, lowest, average =" in front? -> Here I don't need the returned value,
# because the function already wrote into call_log. The result is stored there.

log_call("salad_order", 1, "salad")
# DOUBT: What if there are no named values? -> kwargs is just an empty dictionary {}.

print(call_log)
# DOUBT: Why print call_log and not log_call? -> call_log is the notebook that holds the data.
# log_call is the function (the writer), so printing it would only show the function itself.
# Output: {'pizza_order': {'args': (2, 'pizzas'), 'kwargs': {'topping': 'extra cheese'}},
#          'salad_order': {'args': (1, 'salad'), 'kwargs': {}}}
