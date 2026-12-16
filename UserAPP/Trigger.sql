CREATE OR REPLACE FUNCTION normalize_email()
RETURNS TRIGGER AS $$
BEGIN

    NEW.email := LOWER(TRIM(NEW.email));

    IF NEW.email IS NULL OR NEW.email = '' THEN
        RAISE EXCEPTION 'Email cannot be empty!';
    END IF;


    IF POSITION('@' IN NEW.email) = 0 THEN

        NEW.email := NEW.email || '@gmail.com';

    ELSIF NEW.email LIKE '%@' THEN

        NEW.email := NEW.email || 'gmail.com';


    ELSIF NEW.email LIKE '%@gmail' THEN

        NEW.email := NEW.email || '.com';

    END IF;

    RETURN NEW;

END;
$$ LANGUAGE plpgsql;




DROP TRIGGER IF EXISTS normalize_email_trigger
ON userapp_user;



CREATE TRIGGER normalize_email_trigger
BEFORE INSERT OR UPDATE OF email
ON userapp_user
FOR EACH ROW
EXECUTE FUNCTION normalize_email();