import imaplib
import email
from mail.policy import default
import queue
import threading
from ._base import _Trigger

class EmailTrigger(_Trigger):
    def __init__(self, trigger_manager, username, password, host, system_prompt, mailbox = "INBOX"):
        self.username = username
        self.password = password
        self.system_prompt = system_prompt
        self.trigger_manager = trigger_manager
        self.mailbox = mailbox
        self.host = host

        self.thread = threading.Thread(target = self._email_monitor, args=(self,))

    def start():
        pass

    def _on_new_email(self,message):
        prompt = f"""\
        {SYSTEM_PROMPT}
        {message["From"]}
        {message["Subject"]}
        """

        body = message.get_body(preferencelist=("plain","html"))
        if body:
            prompt += body.get_content()

        message_queue.put()

    def _email_monitor(self):
        with imaplib.IMAP4_SSL(self.host) as imap:
            imap.login(self.username, self.password)
            imap.select(self.mailbox)

            _, data = imap.uid("SEARCH", None, "ALL")
            last_uid = max(map(int, data[0].split()), default=0)

            while True:
                with imap.idle(duration=29*60) as idler:
                    for response, data in idler:
                        if response == "EXISTS":
                            break

                status, data = imap.uid("SEARCH", None, f"UID {last_uid + 1}:*")

                if state != "OK":
                    continue

                for uid in sorted(map(int, data[0].split())):
                    if uid <= last_uid:
                        continue

                    status, data = imap.uid("FETCH", str(uid), "(BODY.PEEK[])")

                    if status != "OK":
                        break

                    raw = next(
                        item[1] for item in data
                        if isinstance(item, tuple)
                    )

                    message = email.message_from_bytes(raw, policy=default)

                    self._on_new_email(message)
                    last_uid = uid


