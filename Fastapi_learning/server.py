# web 应用程序： 遵循http协议
import  socket
sock = socket.socket()

sock.bind(('127.0.0.1', 8080))
sock.listen(5)
while 1 :
    conn,add = sock.accept() # conn就是那个管道 发消息 接收消息都利用这个二
    data = conn.recv(1024)
    print(f"客户端发送的请求信息为 {data}")
    conn.send(b"HTTP/1.1 200 OK\r\nserver:cai\r\n\r\nhello world")
    conn.close()