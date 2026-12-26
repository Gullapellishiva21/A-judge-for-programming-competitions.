
import unittest
import uuid

from app import app, db, User


def uid():
    return uuid.uuid4().hex[:8]


class TestAppConcolic(unittest.TestCase):

    def setUp(self):
        app.config["TESTING"] = True
        self.c = app.test_client()
        self.made = []

    def tearDown(self):
        with app.app_context():
            for n in self.made:
                User.query.filter_by(username=n).delete()
            db.session.commit()

    def add(self, name, email, pw="password1"):
        with app.app_context():
            u = User(username=name, email=email)
            u.set_password(pw)
            db.session.add(u)
            db.session.commit()
        self.made.append(name)

    def reg(self, name, email, pw="password1"):
        return self.c.post("/register", data={"username": name, "email": email, "password": pw})

    def log(self, name, pw="password1"):
        return self.c.post("/login", data={"username": name, "password": pw})

    def test_run1(self):
        n = uid()
        self.made.append(n)
        r = self.reg(n, n + "@t.com")
        self.assertEqual(r.status_code, 302)
        self.assertIn("/login", r.headers["Location"])

    def test_run2(self):
        n, m = uid(), uid()
        self.add(n, n + "@t.com")
        r = self.reg(m, n + "@t.com")
        self.assertIn(b"That email is already registered.", r.data)

    def test_run3(self):
        n = uid()
        self.add(n, n + "@t.com")
        r = self.reg(n, uid() + "@t.com")
        self.assertIn(b"That username is already taken.", r.data)

    def test_run4(self):
        n = uid()
        r = self.reg(n, n + "@t.com", "short")
        self.assertIn(b"Password must be at least 8 characters.", r.data)

    def test_run5(self):
        r = self.c.get("/register")
        self.assertIn(b"Create account", r.data)

    def test_run6(self):
        n = uid()
        self.add(n, n + "@t.com")
        r = self.log(n)
        self.assertEqual(r.status_code, 302)
        self.assertTrue(r.headers["Location"].endswith("/"))

    def test_run7(self):
        n = uid()
        self.add(n, n + "@t.com")
        r = self.log(n, "wrongpass")
        self.assertIn(b"Wrong username or password.", r.data)

    def test_run8(self):
        r = self.log(uid())
        self.assertIn(b"Wrong username or password.", r.data)

    def test_run9(self):
        r = self.c.get("/login")
        self.assertIn(b"Log in", r.data)

    def test_run10(self):
        r = self.c.get("/")
        self.assertEqual(r.status_code, 302)
        self.assertIn("/login", r.headers["Location"])

    def test_run11(self):
        n = uid()
        self.add(n, n + "@t.com")
        self.log(n)
        r = self.c.get("/")
        self.assertIn(("Welcome, " + n).encode(), r.data)

    def test_run12(self):
        r = self.c.get("/logout")
        self.assertEqual(r.status_code, 302)
        self.assertIn("/login", r.headers["Location"])

    def test_run13(self):
        n = uid()
        self.add(n, n + "@t.com")
        self.log(n)
        r = self.c.get("/logout", follow_redirects=True)
        self.assertIn(b"You have been logged out.", r.data)