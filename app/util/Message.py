import app.util.Mtproto as Mtproto
from app.util.StringOperation import padding, current_solar_date, persian_numeral

def channel_about(channels_num):
    """Footer shared by every channel message: explains how the channel works."""
    return (
        "\n<b>🤖 پروکسی‌گرام چطور کار می‌کنه؟</b>\n"
        f"🔍 پروکسی‌گرام پیام‌های <b>{channels_num}</b> کانال پروکسی رو هر لحظه می‌خونه "
        "و پروکسی‌هاشون رو به‌صورت یکتا ذخیره می‌کنه.\n"
        "🖥 بعد روی یه سرور با اینترنت ایران، با یه نسخه تلگرام دونه‌دونه پروکسی‌ها رو امتحان می‌کنه: "
        "اول پینگشون رو چک می‌کنه، بعد با دانلود یه فایل کوچیک سرعت دانلودشون رو حساب می‌کنه.\n"
        "🏆 در آخر بهترین‌ها رو از نظر سرعت و پینگ انتخاب می‌کنه و همین پیام رو هر ۵ دقیقه یه بار آپدیت می‌کنه "
        "تا همیشه لیست تازه‌ی بهترین پروکسی‌ها در دسترس باشه.\n"
        "🆔 @mtprotoAI"
    )


def country_flag(country_code):
    if not country_code or len(country_code) != 2:
        return ""
    return "".join(chr(0x1F1E6 + ord(c) - ord("A")) for c in country_code.upper())


def create_star(ping, speed):
    num_star = 1
    if speed > 2000 and ping < 120:
        num_star = 5
    elif speed > 1000 and ping < 200:
        num_star = 4
    elif speed > 500 and ping < 300:
        num_star = 3
    elif speed > 200 and ping < 400:
        num_star = 2
    return "⭐️" * num_star


def create_message(proxies, connect_num, total, channels_num):
    text = "سریع‌ترین پروکسی‌های انتخاب شده"
    message = f"<b>{text}:</b>\n\n"

    for proxy in proxies:
        url = Mtproto.create_proxy_link(proxy.server, proxy.port, proxy.secret)
        speed = round(proxy.average_speed / 1024, 2)
        speed = f"<b>speed:</b> {padding(speed, 4)} MB/s"
        ping = f"<b>ping:</b> {padding(proxy.average_ping // 1, 5)} ms"
        star = create_star(proxy.average_ping, proxy.average_speed)
        flag = country_flag(proxy.country)
        proxy_info = (
            f"<i><a href='{url}'>{flag} 📶 Connect Proxy {star}</a>\nℹ️ {speed} | {ping}</i>\n"
        )
        message += proxy_info + "\n"

    current_date = current_solar_date()
    message += f"<b>وضعیت مجموعه:</b>\n"
    message += (
        f"📊 <b>{connect_num}</b> پروکسی از <b>{total}</b> پروکسی قابلیت اتصال دارند.\n"
    )
    message += f"📡 <b>{channels_num}</b> کانال پروکسی دائم در حال بررسی شدن هستند.\n"
    # message += f"پست‌ها را با دوستان و عزیزانتان به اشتراک بگذارید. 🙏😍\n"
    message += f"📅 آخرین آپدیت: <i>{current_date}</i>\n"
    message += channel_about(channels_num)
    return message


def create_message_iran(proxies, connect_num, total, channels_num):
    text = "سریع‌ترین پروکسی‌های سرورهای داخل ایران"
    message = f"<b>🇮🇷 {text}:</b>\n\n"

    for proxy in proxies:
        url = Mtproto.create_proxy_link(proxy.server, proxy.port, proxy.secret)
        speed = round(proxy.average_speed / 1024, 2)
        speed = f"<b>speed:</b> {padding(speed, 4)} MB/s"
        ping = f"<b>ping:</b> {padding(proxy.average_ping // 1, 5)} ms"
        star = create_star(proxy.average_ping, proxy.average_speed)
        proxy_info = (
            f"<i><a href='{url}'>🇮🇷 📶 Connect Proxy {star}</a>\nℹ️ {speed} | {ping}</i>\n"
        )
        message += proxy_info + "\n"

    current_date = current_solar_date()
    message += f"<b>وضعیت سرورهای داخل ایران:</b>\n"
    message += (
        f"📊 <b>{connect_num}</b> پروکسی از <b>{total}</b> پروکسی قابلیت اتصال دارند.\n"
    )
    message += f"📡 <b>{channels_num}</b> کانال پروکسی دائم در حال بررسی شدن هستند.\n"
    message += f"📅 آخرین آپدیت: <i>{current_date}</i>\n"
    message += channel_about(channels_num)
    return message
