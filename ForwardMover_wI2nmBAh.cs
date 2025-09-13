using UnityEngine;

/// <summary>
/// A simple Unity script that moves an object forward along its local Z-axis.
/// </summary>
public class ForwardMover_wI2nmBAh : MonoBehaviour
{
    [Tooltip("The speed at which the object moves forward.")]
    public float moveSpeed = 5.0f;

    /// <summary>
    /// Called once per frame. Moves the object forward.
    /// </summary>
    void Update()
    {
        // Move the object forward along its local z-axis
        transform.Translate(Vector3.forward * moveSpeed * Time.deltaTime);
    }
}