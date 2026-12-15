import time

class Timer:

    def __init__(self,root,callback):

        self.root = root
        self.callback = callback

        self.start_time = None
        self.elapsed_time = 0

        self.running = False
        self.after_id = None

    def start(self):

        if self.running:
            return

        self.start_time = time.time()
        self.elapsed_time = 0
        self.running = True

        self.update()

    def update(self):

        if not self.running:
            return

        self.elapsed_time = time.time() - self.start_time

        self.callback(self.elapsed_time)

        self.after_id = self.root.after(1000,self.update)

    def stop(self):

        if not self.running:
            return

        self.elapsed_time = time.time() - self.start_time
        self.running = False

        if self.after_id is not None:
            self.root.after_cancel(self.after_id)
            self.after_id = None

    def get_elapsed_time(self):

        if self.running:
            return time.time() - self.start_time

        return self.elapsed_time
        