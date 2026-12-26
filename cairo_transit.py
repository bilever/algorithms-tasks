import heapq

MIN_PER_STOP = 2
SWITCH_PENALTY = 5


def parse_stations(raw_str):
    return [name.strip() for name in raw_str.split(",")]


LINE_3_BASE = parse_stations(
    "Adly Mansour, El Haykestep, Omar Ibn El Khattab, Qubaa, Hesham Barakat, "
    "El Nozha, Nadi El Shams, Alf Maskan, Heliopolis, Haroun, Al Ahram, "
    "Koleyet El Banat, Stadium, Fair Zone, Abbassia, Abdou Pasha, El Geish, "
    "Bab El Shaaria, Attaba, Nasser, Maspero, Safaa Hegazy, Kit Kat"
)

METRO_LINES = {
    "1": parse_stations(
        "Helwan, Ain Helwan, Helwan University, Wadi Hof, Hadayek Helwan, El Maasara, "
        "Tora El Asmant, Kozzika, Tora El Balad, Thakanat El Maadi, Maadi, Hadayek El Maadi, "
        "Dar El Salam, El Zahraa, Mar Girgis, El Malek El Saleh, Sayeda Zeinab, Saad Zaghloul, "
        "Sadat, Nasser, Orabi, Al Shohadaa, Ghamra, El Demerdash, Manshiet El Sadr, "
        "Kobri El Qobba, Hammamat El Qobba, Saray El Qobba, Hadayek El Zaitoun, "
        "Helmeyet El Zaitoun, El Matareyya, Ain Shams, Ezbet El Nakhl, El Marg, New El Marg"
    ),
    "2": parse_stations(
        "Shubra El Kheima, Koliet El Zeraa, Mezallat, Khalafawy, St Teresa, Rod El Farag, "
        "Massara, Al Shohadaa, Attaba, Mohamed Naguib, Sadat, Opera, Dokki, El Bohooth, "
        "Cairo University, Faisal, Giza, Omm El Misryeen, Sakiat Mekki, El Mounib"
    ),
    "3A": LINE_3_BASE + parse_stations("Sudan, Imbaba, El Bohy, El Qawmia, Ring Road, Rod El Farag Axis"),
    "3B": LINE_3_BASE + parse_stations("Tawfikia, Wadi El Nil, Gamat El Dowal, Boulak El Dakrour, Cairo University"),
}


def create_network():
    net = {}
    for line_id, st_list in METRO_LINES.items():
        for idx in range(len(st_list) - 1):
            u = (st_list[idx], line_id)
            v = (st_list[idx + 1], line_id)
            net.setdefault(u, []).append(v)
            net.setdefault(v, []).append(u)

    all_nodes = list(net.keys())
    for st, ln in all_nodes:
        transfers = [(s2, l2) for s2, l2 in all_nodes if s2 == st and l2 != ln]
        net[(st, ln)].extend(transfers)
    return net


NETWORK = create_network()


def get_shortest_path(origin, dest, priority="time"):
    all_names = {st for st, _ in NETWORK}
    if origin not in all_names or dest not in all_names:
        raise ValueError("اسم المحطة غير صحيح أو غير موجود")

    pq = [((0, 0), 0, 0, [node]) for node in NETWORK if node[0] == origin]
    heapq.heapify(pq)
    seen = set()

    while pq:
        _, total_min, total_stops, route = heapq.heappop(pq)
        curr = route[-1]

        if curr[0] == dest:
            return {"total_time": total_min, "total_stops": total_stops, "route": route}

        if curr in seen:
            continue
        seen.add(curr)

        for nxt in NETWORK[curr]:
            is_switch = (nxt[0] == curr[0])
            new_min = total_min + (SWITCH_PENALTY if is_switch else MIN_PER_STOP)
            new_stops = total_stops + (0 if is_switch else 1)
            cost = (new_min, new_stops) if priority == "time" else (new_stops, new_min)
            heapq.heappush(pq, (cost, new_min, new_stops, route + [nxt]))


def display_trip(info):
    route = info["route"]
    for idx, (st, ln) in enumerate(route):
        if idx > 0 and st == route[idx - 1][0]:
            print(f"  ---> تحويل إلى الخط {ln}")
        else:
            print(f"- {st} [خط {ln}]")
    print(f"\nإجمالي المحطات: {info['total_stops']} | المدة المتوقعة: {info['total_time']} دقيقة")


if __name__ == "__main__":
    src = input("محطة القيام: ").strip()
    dst = input("محطة الوصول: ").strip()
    pref = input("الأولوية (time / stations): ").strip() or "time"
    try:
        trip = get_shortest_path(src, dst, pref)
        display_trip(trip)
    except ValueError as err:
        print(err)
