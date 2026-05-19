class BlogNotFoundException(Exception):
    def __init__(self, blog_id :int):
        self.blog_id = blog_id


class UnauthorizedBlogAccess(Exception):
    pass
