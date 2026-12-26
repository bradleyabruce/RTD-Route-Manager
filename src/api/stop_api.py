import utils.connection as connection
from classes.stop import Stop

def get_stop_by_stop_id(stop_id):
    stop_query = f'''
        SELECT 
            stop_id,
            stop_code,
            stop_name,
            stop_desc,
            stop_lat,
            stop_lon,
            zone_id,
            stop_url,
            location_type,
            parent_station,
            stop_timezone,
            wheelchair_boarding,
            platform_code
        FROM [STOPS]
        WHERE stop_id = {stop_id}
        LIMIT 1
        '''
    
    stop = connection.query_into_single_object(stop_query, Stop)
    return stop

def get_all_routes_for_stop_id(stop_id):
    all_routes_for_stop_id_query = f'''
        SELECT DISTINCT
            r.route_id
        FROM [ROUTES] r
        LEFT JOIN [TRIPS] t ON r.route_id = t.route_id
        LEFT JOIN [STOP_TIMES] st ON st.trip_id = t.trip_id
        WHERE stop_id = {stop_id}
        ORDER BY r.route_id
        '''
    
    route_ids = connection.query_into_object_array(all_routes_for_stop_id_query, str)
    return route_ids