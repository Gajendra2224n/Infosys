def outer(): #function
    msg="hii from jaipur"
    def inner():  #another function in outer function
        print(msg)
    inner()

outer()